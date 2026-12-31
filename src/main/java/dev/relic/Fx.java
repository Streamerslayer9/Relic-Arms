package dev.relic;

import net.minecraft.particle.ParticleEffect;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvent;
import net.minecraft.util.math.Vec3d;

/** Particle shapes built from the pixel sprites. */
public final class Fx {
    public static void burst(ServerWorld w, ParticleEffect p, Vec3d at, int count, double spread) {
        w.spawnParticles(p, at.x, at.y, at.z, count, spread, spread, spread, 0.05);
    }

    public static void ring(ServerWorld w, ParticleEffect p, Vec3d center, double radius) {
        int points = Math.max(12, (int) (radius * 9));
        for (int i = 0; i < points; i++) {
            double a = Math.PI * 2 * i / points;
            burst(w, p, center.add(Math.cos(a) * radius, 0, Math.sin(a) * radius), 1, 0);
        }
    }

    public static void line(ServerWorld w, ParticleEffect p, Vec3d from, Vec3d to) {
        Vec3d delta = to.subtract(from);
        int steps = Math.max(1, (int) (delta.length() * 4));
        for (int i = 0; i <= steps; i++) burst(w, p, from.add(delta.multiply((double) i / steps)), 1, 0);
    }

    /** Jagged, blocky lightning between two points. */
    public static void bolt(ServerWorld w, ParticleEffect p, Vec3d from, Vec3d to) {
        Vec3d last = from;
        for (int i = 1; i <= 6; i++) {
            Vec3d next = from.lerp(to, i / 6.0);
            if (i < 6) next = next.add(w.random.nextDouble() - 0.5, w.random.nextDouble() - 0.5, w.random.nextDouble() - 0.5);
            line(w, p, last, next);
            last = next;
        }
    }

    public static void sound(ServerWorld w, Vec3d at, SoundEvent sound, float pitch) {
        w.playSound(null, at.x, at.y, at.z, sound, SoundCategory.PLAYERS, 1.0f, pitch);
    }
}
