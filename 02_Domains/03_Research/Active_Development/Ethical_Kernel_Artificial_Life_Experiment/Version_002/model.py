"""Concord artificial life costly resource sharing v0.2.0. Standard library only."""
from dataclasses import dataclass, asdict
import random

VERSION = "0.2.0"


@dataclass(frozen=True)
class Config:
    width: int = 40
    height: int = 28
    initial_population: int = 60
    initial_energy: int = 14
    max_energy: int = 40
    metabolism: int = 2
    food_capacity: int = 8
    intake: int = 4
    regrowth: float = 0.16
    birth_threshold: int = 24
    birth_probability: float = 0.10
    max_age: int = 100
    strategy: str = "independent"  # independent, sharing, mixed
    share_amount: int = 4
    share_cost: int = 1
    donor_reserve: int = 18
    recipient_threshold: int = 8

    def __post_init__(self):
        for name in ("width", "height", "initial_population", "initial_energy",
                     "max_energy", "metabolism", "food_capacity", "intake",
                     "birth_threshold", "max_age", "share_amount", "share_cost", "donor_reserve", "recipient_threshold"):
            if type(getattr(self, name)) is not int:
                raise ValueError(f"{name} must be an integer")
        if min(self.width, self.height) < 2:
            raise ValueError("world dimensions must be at least 2")
        if not 0 <= self.initial_population <= self.width * self.height:
            raise ValueError("initial_population exceeds world capacity or is negative")
        if not 0 < self.initial_energy <= self.max_energy:
            raise ValueError("require 0 < initial_energy <= max_energy")
        if not 0 < self.metabolism or self.intake < 0 or self.food_capacity < 0:
            raise ValueError("invalid metabolism, intake or food capacity")
        if not 2 <= self.birth_threshold <= self.max_energy or self.max_age < 1:
            raise ValueError("invalid birth threshold or max age")
        if not all(0 <= p <= 1 for p in (self.regrowth, self.birth_probability)):
            raise ValueError("probabilities must be in [0,1]")
        if self.strategy not in ("independent", "sharing", "mixed"):
            raise ValueError("invalid strategy")
        if self.share_amount < 1 or self.share_cost < 0:
            raise ValueError("invalid sharing amount or cost")
        if not 0 <= self.recipient_threshold < self.donor_reserve <= self.max_energy:
            raise ValueError("require 0 <= recipient threshold < donor reserve <= max energy")


@dataclass
class Organism:
    id: int
    x: int
    y: int
    energy: int
    age: int = 0
    shares: bool = False


class World:
    """Hard boundaries, one organism per cell, random sequential activation."""

    def __init__(self, config: Config, seed: int):
        self.c = config
        self.seed = seed
        self.rng = random.Random(seed)
        self.environment_rng = random.Random(f"{seed}:environment")
        self.assignment_rng = random.Random(f"{seed}:assignment")
        self.share_rng = random.Random(f"{seed}:sharing")
        self.tick = 0
        self.food = [self.rng.randrange(config.food_capacity + 1)
                     for _ in range(config.width * config.height)]
        self.agents = {}
        self.occupied = {}
        self.next_id = 0
        self.births = self.starved = self.aged = 0
        self.energy_eaten = self.energy_regrown = self.energy_spent = self.energy_lost = 0
        self.dead_age_sum = 0
        self.transfer_count = self.energy_transferred = self.transfer_cost = 0
        self.to_independent = self.to_sharing = 0
        self.strategy_births = {False: 0, True: 0}
        self.strategy_deaths = {False: 0, True: 0}
        self.strategy_dead_age = {False: 0, True: 0}
        cells = self.rng.sample(range(len(self.food)), config.initial_population)
        n_sharing = config.initial_population if config.strategy == "sharing" else (
            config.initial_population // 2 if config.strategy == "mixed" else 0)
        sharing_cells = set(self.assignment_rng.sample(cells, n_sharing))
        for cell in cells:
            self._add(cell % config.width, cell // config.width, config.initial_energy,
                      cell in sharing_cells)
        self.initial_sharing = n_sharing
        self.initial_food = sum(self.food)
        self.initial_body_energy = sum(a.energy for a in self.agents.values())

    def _add(self, x, y, energy, shares=False):
        a = Organism(self.next_id, x, y, energy, shares=shares)
        self.next_id += 1
        assert (x, y) not in self.occupied
        self.agents[a.id] = a
        self.occupied[x, y] = a.id
        return a

    def _empty_neighbours(self, a):
        return [(x, y) for x, y in ((a.x-1, a.y), (a.x+1, a.y),
                                   (a.x, a.y-1), (a.x, a.y+1))
                if 0 <= x < self.c.width and 0 <= y < self.c.height
                and (x, y) not in self.occupied]

    def _die(self, a, starvation):
        self.energy_lost += a.energy
        self.dead_age_sum += a.age
        self.strategy_deaths[a.shares] += 1
        self.strategy_dead_age[a.shares] += a.age
        if starvation:
            self.starved += 1
        else:
            self.aged += 1
        del self.occupied[a.x, a.y]
        del self.agents[a.id]

    def _share(self, a):
        """One costly, local offer to a low-energy neighbour, irrespective of type."""
        c = self.c
        if not a.shares or a.energy < c.donor_reserve + c.share_cost + 1:
            return
        ids = [self.occupied[pos] for pos in ((a.x-1,a.y),(a.x+1,a.y),
                 (a.x,a.y-1),(a.x,a.y+1)) if pos in self.occupied]
        candidates = [self.agents[i] for i in ids
                      if self.agents[i].energy <= c.recipient_threshold]
        if not candidates:
            return
        target = self.share_rng.choice(candidates)
        amount = min(c.share_amount, a.energy-c.donor_reserve-c.share_cost,
                     c.max_energy-target.energy)
        if amount <= 0:
            return
        a.energy -= amount + c.share_cost
        target.energy += amount
        self.transfer_count += 1
        self.energy_transferred += amount
        self.transfer_cost += c.share_cost
        if target.shares:
            self.to_sharing += amount
        else:
            self.to_independent += amount

    def step(self):
        """Regrow, then each organism present at tick start acts once.
        Newborns may occupy space but do not act until the next tick.
        """
        c = self.c
        self.tick += 1
        for i, v in enumerate(self.food):
            draw = self.environment_rng.random()  # one draw per cell even when full
            if v < c.food_capacity and draw < c.regrowth:
                self.food[i] += 1
                self.energy_regrown += 1
        ids = list(self.agents)
        self.rng.shuffle(ids)
        for aid in ids:
            a = self.agents[aid]
            a.age += 1
            spent = min(a.energy, c.metabolism)
            a.energy -= spent
            self.energy_spent += spent
            if a.energy == 0:
                self._die(a, True)
                continue
            if a.age >= c.max_age:
                self._die(a, False)
                continue
            x, y = self.rng.choice(self._empty_neighbours(a) + [(a.x, a.y)])
            del self.occupied[a.x, a.y]
            a.x, a.y = x, y
            self.occupied[x, y] = aid
            i = y * c.width + x
            eaten = min(self.food[i], c.intake, c.max_energy - a.energy)
            self.food[i] -= eaten
            a.energy += eaten
            self.energy_eaten += eaten
            self._share(a)
            if a.energy >= c.birth_threshold and self.rng.random() < c.birth_probability:
                free = self._empty_neighbours(a)
                if free:
                    x, y = self.rng.choice(free)
                    share = a.energy // 2
                    a.energy -= share
                    self._add(x, y, share, a.shares)
                    self.births += 1
                    self.strategy_births[a.shares] += 1

    def stats(self):
        n = len(self.agents)
        deaths = self.starved + self.aged
        energy = sum(a.energy for a in self.agents.values())
        sharing_n = sum(a.shares for a in self.agents.values())
        return dict(tick=self.tick, population=n, births=self.births,
                    sharing_population=sharing_n, independent_population=n-sharing_n,
                    sharing_births=self.strategy_births[True], independent_births=self.strategy_births[False],
                    sharing_deaths=self.strategy_deaths[True], independent_deaths=self.strategy_deaths[False],
                    sharing_mean_completed_lifespan=self.strategy_dead_age[True]/self.strategy_deaths[True] if self.strategy_deaths[True] else None,
                    independent_mean_completed_lifespan=self.strategy_dead_age[False]/self.strategy_deaths[False] if self.strategy_deaths[False] else None,
                    transfer_count=self.transfer_count, energy_transferred=self.energy_transferred,
                    transfer_cost=self.transfer_cost, to_sharing=self.to_sharing, to_independent=self.to_independent,
                    starvation_deaths=self.starved, age_deaths=self.aged,
                    food=sum(self.food), body_energy=energy,
                    mean_energy=energy/n if n else None,
                    mean_living_age=sum(a.age for a in self.agents.values())/n if n else None,
                    mean_completed_lifespan=self.dead_age_sum/deaths if deaths else None,
                    energy_eaten=self.energy_eaten, energy_regrown=self.energy_regrown,
                    energy_spent=self.energy_spent, energy_lost=self.energy_lost)

    def check(self):
        assert len(self.occupied) == len(self.agents)
        assert all(self.occupied[a.x, a.y] == a.id and 0 < a.energy <= self.c.max_energy
                   and 0 <= a.age < self.c.max_age
                   and 0 <= a.x < self.c.width and 0 <= a.y < self.c.height
                   for a in self.agents.values())
        assert all(0 <= v <= self.c.food_capacity for v in self.food)
        assert len(self.agents) == self.c.initial_population + self.births - self.starved - self.aged
        assert sum(self.food) == self.initial_food + self.energy_regrown - self.energy_eaten
        assert sum(a.energy for a in self.agents.values()) == (
            self.initial_body_energy + self.energy_eaten - self.energy_spent - self.energy_lost - self.transfer_cost)
        assert self.energy_transferred == self.to_independent + self.to_sharing
        assert self.transfer_cost == self.c.share_cost * self.transfer_count
        assert sum(a.shares for a in self.agents.values()) == self.initial_sharing + self.strategy_births[True] - self.strategy_deaths[True]
        assert sum(not a.shares for a in self.agents.values()) == (
            self.c.initial_population - self.initial_sharing + self.strategy_births[False] - self.strategy_deaths[False])

    def frame(self):
        return dict(stats=self.stats(), food=self.food.copy(),
                    agents=[[a.x, a.y, a.energy, a.age, a.shares] for a in self.agents.values()])


def simulate(config, seed, steps, sample_every=1, frames=False, verify=False):
    if steps < 0 or sample_every < 1:
        raise ValueError("steps must be nonnegative and sample_every positive")
    world = World(config, seed)
    history = [world.stats()]
    snapshots = [world.frame()] if frames else []
    peak = len(world.agents)
    extinction = 0 if not world.agents else None
    for _ in range(steps):
        world.step()
        if verify:
            world.check()
        peak = max(peak, len(world.agents))
        if extinction is None and not world.agents:
            extinction = world.tick
        if world.tick % sample_every == 0 or world.tick == steps:
            history.append(world.stats())
            if frames:
                snapshots.append(world.frame())
    return dict(version=VERSION, seed=seed, config=asdict(config), steps=steps,
                sample_every=sample_every, peak_population=peak,
                extinction_tick=extinction, survived_horizon=extinction is None,
                history=history, frames=snapshots)
