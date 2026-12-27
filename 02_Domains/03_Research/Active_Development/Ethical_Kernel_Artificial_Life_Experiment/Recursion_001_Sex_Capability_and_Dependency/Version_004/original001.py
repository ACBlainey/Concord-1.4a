"""Concord artificial life baseline v0.1.0. Standard library only."""
from dataclasses import dataclass, asdict
import random

VERSION = "0.1.0"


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

    def __post_init__(self):
        for name in ("width", "height", "initial_population", "initial_energy",
                     "max_energy", "metabolism", "food_capacity", "intake",
                     "birth_threshold", "max_age"):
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


@dataclass
class Organism:
    id: int
    x: int
    y: int
    energy: int
    age: int = 0


class World:
    """Hard boundaries, one organism per cell, random sequential activation."""

    def __init__(self, config: Config, seed: int):
        self.c = config
        self.seed = seed
        self.rng = random.Random(seed)
        self.tick = 0
        self.food = [self.rng.randrange(config.food_capacity + 1)
                     for _ in range(config.width * config.height)]
        self.agents = {}
        self.occupied = {}
        self.next_id = 0
        self.births = self.starved = self.aged = 0
        self.energy_eaten = self.energy_regrown = self.energy_spent = self.energy_lost = 0
        self.dead_age_sum = 0
        for cell in self.rng.sample(range(len(self.food)), config.initial_population):
            self._add(cell % config.width, cell // config.width, config.initial_energy)
        self.initial_food = sum(self.food)
        self.initial_body_energy = sum(a.energy for a in self.agents.values())

    def _add(self, x, y, energy):
        a = Organism(self.next_id, x, y, energy)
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
        if starvation:
            self.starved += 1
        else:
            self.aged += 1
        del self.occupied[a.x, a.y]
        del self.agents[a.id]

    def step(self):
        """Regrow, then each organism present at tick start acts once.
        Newborns may occupy space but do not act until the next tick.
        """
        c = self.c
        self.tick += 1
        for i, v in enumerate(self.food):
            if v < c.food_capacity and self.rng.random() < c.regrowth:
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
            if a.energy >= c.birth_threshold and self.rng.random() < c.birth_probability:
                free = self._empty_neighbours(a)
                if free:
                    x, y = self.rng.choice(free)
                    share = a.energy // 2
                    a.energy -= share
                    self._add(x, y, share)
                    self.births += 1

    def stats(self):
        n = len(self.agents)
        deaths = self.starved + self.aged
        energy = sum(a.energy for a in self.agents.values())
        return dict(tick=self.tick, population=n, births=self.births,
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
            self.initial_body_energy + self.energy_eaten - self.energy_spent - self.energy_lost)

    def frame(self):
        return dict(stats=self.stats(), food=self.food.copy(),
                    agents=[[a.x, a.y, a.energy, a.age] for a in self.agents.values()])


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
