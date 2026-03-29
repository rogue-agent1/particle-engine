#!/usr/bin/env python3
"""Particle engine — emitters, forces, lifecycle management."""
import random, math, sys

class Particle:
    def __init__(self, x, y, vx, vy, life=2.0, color="*"):
        self.x = x; self.y = y; self.vx = vx; self.vy = vy
        self.life = life; self.max_life = life; self.color = color; self.alive = True
    def update(self, dt):
        self.x += self.vx * dt; self.y += self.vy * dt
        self.life -= dt
        if self.life <= 0: self.alive = False

class Emitter:
    def __init__(self, x, y, rate=10, spread=1.0, speed=50, lifetime=2.0):
        self.x = x; self.y = y; self.rate = rate; self.spread = spread
        self.speed = speed; self.lifetime = lifetime; self.accum = 0
    def emit(self, dt):
        self.accum += self.rate * dt; particles = []
        while self.accum >= 1:
            angle = random.uniform(-self.spread, self.spread)
            spd = self.speed * random.uniform(0.5, 1.5)
            vx = math.cos(angle) * spd; vy = math.sin(angle) * spd
            life = self.lifetime * random.uniform(0.5, 1.5)
            chars = [".", "*", "o", "O", "@"]
            particles.append(Particle(self.x, self.y, vx, vy, life, random.choice(chars)))
            self.accum -= 1
        return particles

class ParticleSystem:
    def __init__(self):
        self.particles = []; self.emitters = []; self.forces = []
        self.stats = {"spawned": 0, "alive": 0, "peak": 0}
    def add_emitter(self, emitter): self.emitters.append(emitter)
    def add_force(self, force): self.forces.append(force)
    def update(self, dt):
        for e in self.emitters:
            new = e.emit(dt); self.particles.extend(new); self.stats["spawned"] += len(new)
        for p in self.particles:
            for force in self.forces: force(p, dt)
            p.update(dt)
        self.particles = [p for p in self.particles if p.alive]
        self.stats["alive"] = len(self.particles)
        self.stats["peak"] = max(self.stats["peak"], self.stats["alive"])

def gravity(p, dt): p.vy -= 98 * dt
def wind(p, dt): p.vx += 20 * dt
def drag(p, dt): p.vx *= 0.99; p.vy *= 0.99

if __name__ == "__main__":
    ps = ParticleSystem()
    ps.add_emitter(Emitter(0, 0, rate=20, spread=1.5, speed=80, lifetime=1.5))
    ps.add_force(gravity); ps.add_force(drag)
    for i in range(20):
        ps.update(0.05)
    print(f"Particle System:")
    print(f"  Alive: {ps.stats['alive']}, Peak: {ps.stats['peak']}, Total spawned: {ps.stats['spawned']}")
    for p in ps.particles[:5]:
        print(f"  {p.color} at ({p.x:.1f}, {p.y:.1f}) vel=({p.vx:.1f}, {p.vy:.1f}) life={p.life:.2f}")
