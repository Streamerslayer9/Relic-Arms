package dev.relic;

import java.util.HashSet;
import java.util.List;
import java.util.Set;
import net.minecraft.component.DataComponentTypes;
import net.minecraft.component.type.NbtComponent;
import net.minecraft.entity.Entity;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.decoration.ArmorStandEntity;
import net.minecraft.entity.effect.StatusEffect;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.passive.TameableEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleEffect;
import net.minecraft.registry.entry.RegistryEntry;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.hit.HitResult;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Vec3d;

public final class Abilities {
    // ---- helpers ----
    private static ParticleEffect fx(String id) {
        return Weapons.PARTICLES.get(id);
    }

    private static boolean hostileTo(ServerPlayerEntity p, Entity e) {
        if (e == p || !(e instanceof LivingEntity living) || !living.isAlive()) return false;
        if (e instanceof ArmorStandEntity || e.isSpectator()) return false;
        if (e instanceof PlayerEntity other && !p.shouldDamagePlayer(other)) return false;
        return !(e instanceof TameableEntity pet && pet.isOwner(p));
    }

    private static List<LivingEntity> around(ServerWorld w, ServerPlayerEntity p, Vec3d at, double r) {
        return w.getEntitiesByClass(LivingEntity.class, new Box(at, at).expand(r),
                e -> hostileTo(p, e) && e.squaredDistanceTo(at) <= (r + 1) * (r + 1));
    }

    private static List<LivingEntity> cone(ServerWorld w, ServerPlayerEntity p, double range) {
        Vec3d look = p.getRotationVec(1f);
        return around(w, p, p.getPos(), range).stream()
                .filter(e -> p.canSee(e) && e.getPos().subtract(p.getPos()).normalize().dotProduct(look) > 0.4)
                .toList();
    }

    private static void hurt(ServerPlayerEntity p, LivingEntity e, float amount) {
        e.damage(p.getServerWorld().getDamageSources().playerAttack(p), amount);
    }

    private static void effect(LivingEntity e, RegistryEntry<StatusEffect> type, int ticks, int amp) {
        e.addStatusEffect(new StatusEffectInstance(type, ticks, amp));
    }

    private static void push(Entity e, Vec3d velocity) {
        e.addVelocity(velocity.x, velocity.y, velocity.z);
        e.velocityModified = true;
    }

    private static Vec3d flatLook(ServerPlayerEntity p) {
        double yaw = Math.toRadians(p.getYaw());
        return new Vec3d(-Math.sin(yaw), 0, Math.cos(yaw));
    }

    private static boolean stillThere(ServerWorld w, ServerPlayerEntity p) {
        return p.isAlive() && !p.isDisconnected() && p.getServerWorld() == w;
    }

    private static boolean fits(ServerWorld w, ServerPlayerEntity p, Vec3d to) {
        return w.isSpaceEmpty(p, p.getBoundingBox().offset(to.subtract(p.getPos())));
    }

    public static int souls(ItemStack stack) {
        return stack.getOrDefault(DataComponentTypes.CUSTOM_DATA, NbtComponent.DEFAULT).copyNbt().getInt("souls");
    }

    private static void setSouls(ItemStack stack, int value) {
        NbtComponent.set(DataComponentTypes.CUSTOM_DATA, stack, nbt -> nbt.putInt("souls", value));
    }

    public static void addSoul(ItemStack stack) {
        setSouls(stack, Math.min(10, souls(stack) + 1));
    }

    // ---- the fifteen abilities ----
    public static boolean spikeBurst(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        Vec3d c = p.getPos().add(0, 1, 0);
        for (int i = 0; i < 16; i++) {
            double a = Math.PI * i / 8;
            Fx.line(w, fx("gravemaw"), c, c.add(Math.cos(a) * 4.5, 0, Math.sin(a) * 4.5));
        }
        for (LivingEntity e : around(w, p, p.getPos(), 4.5)) {
            hurt(p, e, 7);
            effect(e, StatusEffects.WITHER, 80, 0);
        }
        Fx.sound(w, c, SoundEvents.BLOCK_ANVIL_LAND, 1.4f);
        return true;
    }

    public static boolean glacialNova(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        Vec3d c = p.getPos();
        Set<LivingEntity> hit = new HashSet<>();
        Fx.sound(w, c, SoundEvents.BLOCK_GLASS_BREAK, 0.6f);
        Tasks.add(age -> {
            double r = 1 + age;
            Fx.ring(w, fx("aurora_axe"), c.add(0, 0.3, 0), r);
            for (LivingEntity e : around(w, p, c, r)) {
                if (!hit.add(e)) continue;
                hurt(p, e, 5);
                effect(e, StatusEffects.SLOWNESS, 100, 3);
                e.setFrozenTicks(e.getMinFreezeDamageTicks() + 100);
            }
            return age < 5;
        });
        return true;
    }

    public static boolean tidalLance(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        Vec3d start = p.getEyePos();
        Vec3d dir = p.getRotationVec(1f);
        float damage = p.isTouchingWaterOrRain() ? 11 : 7;
        Set<LivingEntity> hit = new HashSet<>();
        p.extinguish();
        Fx.sound(w, start, SoundEvents.ENTITY_PLAYER_SPLASH_HIGH_SPEED, 1.2f);
        Tasks.add(age -> {
            for (int step = 1; step <= 2; step++) {
                Vec3d at = start.add(dir.multiply(age * 2 + step));
                if (!w.getBlockState(net.minecraft.util.math.BlockPos.ofFloored(at)).getCollisionShape(w, net.minecraft.util.math.BlockPos.ofFloored(at)).isEmpty()) return false;
                Fx.burst(w, fx("tidecaller"), at, 8, 0.25);
                for (LivingEntity e : around(w, p, at, 1.2)) {
                    if (!hit.add(e)) continue;
                    hurt(p, e, damage);
                    push(e, dir.multiply(1.1).add(0, 0.25, 0));
                }
            }
            return age < 10;
        });
        return true;
    }

    public static boolean homeRun(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        List<LivingEntity> targets = cone(w, p, 4.5);
        if (targets.isEmpty()) return false;
        for (LivingEntity e : targets) {
            hurt(p, e, 6);
            push(e, flatLook(p).multiply(2.6).add(0, 0.7, 0));
            Fx.burst(w, fx("barbed_bat"), e.getEyePos(), 20, 0.4);
        }
        Fx.sound(w, p.getPos(), SoundEvents.ENTITY_PLAYER_ATTACK_KNOCKBACK, 0.6f);
        return true;
    }

    public static boolean thornGuard(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        effect(p, StatusEffects.RESISTANCE, 100, 1);
        Fx.sound(w, p.getPos(), SoundEvents.ITEM_ARMOR_EQUIP_NETHERITE.value(), 0.8f);
        Tasks.add(age -> {
            if (!stillThere(w, p)) return false;
            if (age % 4 == 0) Fx.ring(w, fx("ironthorn"), p.getPos().add(0, 1, 0), 1.6);
            if (age % 20 == 0) {
                for (LivingEntity e : around(w, p, p.getPos(), 2.5)) {
                    hurt(p, e, 3);
                    push(e, e.getPos().subtract(p.getPos()).normalize().multiply(0.6));
                }
            }
            return age < 100;
        });
        return true;
    }

    public static boolean prismStep(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        LivingEntity target = cone(w, p, 12).stream()
                .min((a, b) -> Double.compare(a.squaredDistanceTo(p), b.squaredDistanceTo(p))).orElse(null);
        if (target == null) return false;
        double yaw = Math.toRadians(target.getYaw());
        Vec3d behind = target.getPos().add(Math.sin(yaw) * 1.4, 0, -Math.cos(yaw) * 1.4);
        if (!fits(w, p, behind)) return false;
        Fx.line(w, fx("prism_karambit"), p.getEyePos(), target.getEyePos());
        p.requestTeleport(behind.x, behind.y, behind.z);
        hurt(p, target, 9);
        effect(p, StatusEffects.SPEED, 60, 1);
        Fx.sound(w, behind, SoundEvents.ENTITY_ENDERMAN_TELEPORT, 1.6f);
        return true;
    }

    public static boolean earthbreaker(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        if (!p.isOnGround()) return false;
        Vec3d c = p.getPos();
        Set<LivingEntity> hit = new HashSet<>();
        Fx.sound(w, c, SoundEvents.ENTITY_IRON_GOLEM_ATTACK, 0.5f);
        Tasks.add(age -> {
            double r = 1.5 + age * 0.8;
            Fx.ring(w, fx("runeforged_hammer"), c.add(0, 0.2, 0), r);
            for (LivingEntity e : around(w, p, c, r)) {
                if (!hit.add(e)) continue;
                hurt(p, e, 9);
                push(e, new Vec3d(0, 0.9, 0));
            }
            return age < 6;
        });
        return true;
    }

    public static boolean soulHarvest(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        int stored = souls(s);
        if (stored == 0) {
            p.sendMessage(Text.translatable("message.relicarms.no_souls"), true);
            return false;
        }
        setSouls(s, 0);
        for (LivingEntity e : around(w, p, p.getPos(), 6)) {
            hurt(p, e, 4 + stored);
            Fx.line(w, fx("soulreaper_scythe"), e.getEyePos(), p.getEyePos());
        }
        p.heal(stored);
        Fx.ring(w, fx("soulreaper_scythe"), p.getPos().add(0, 1, 0), 6);
        Fx.sound(w, p.getPos(), SoundEvents.ENTITY_EVOKER_CAST_SPELL, 0.7f);
        return true;
    }

    public static boolean eruption(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        Vec3d origin = p.getPos();
        Vec3d dir = flatLook(p);
        Set<LivingEntity> hit = new HashSet<>();
        Tasks.add(age -> {
            if (age % 3 != 0) return true;
            Vec3d at = origin.add(dir.multiply(2 + age / 3 * 2));
            Fx.burst(w, fx("cinderbrand"), at.add(0, 0.8, 0), 35, 0.6);
            Fx.sound(w, at, SoundEvents.ENTITY_BLAZE_SHOOT, 0.7f);
            for (LivingEntity e : around(w, p, at, 2)) {
                if (!hit.add(e)) continue;
                hurt(p, e, 8);
                e.setOnFireFor(5);
            }
            return age < 12;
        });
        return true;
    }

    public static boolean chainLightning(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        LivingEntity target = cone(w, p, 14).stream()
                .min((a, b) -> Double.compare(a.squaredDistanceTo(p), b.squaredDistanceTo(p))).orElse(null);
        if (target == null) return false;
        Set<LivingEntity> hit = new HashSet<>();
        Vec3d from = p.getEyePos();
        float damage = 9;
        while (target != null && hit.size() < 5) {
            Vec3d to = target.getEyePos();
            Fx.bolt(w, fx("stormpike"), from, to);
            hurt(p, target, damage);
            hit.add(target);
            damage *= 0.8f;
            from = to;
            LivingEntity last = target;
            target = around(w, p, last.getPos(), 6).stream().filter(e -> !hit.contains(e) && last.canSee(e))
                    .min((a, b) -> Double.compare(a.squaredDistanceTo(last), b.squaredDistanceTo(last))).orElse(null);
        }
        Fx.sound(w, p.getPos(), SoundEvents.ENTITY_LIGHTNING_BOLT_THUNDER, 1.6f);
        return true;
    }

    public static boolean venomCloud(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        HitResult aim = p.raycast(12, 1f, false);
        Vec3d c = aim.getPos();
        Fx.sound(w, c, SoundEvents.ENTITY_SPLASH_POTION_BREAK, 0.8f);
        Tasks.add(age -> {
            if (age % 4 == 0) Fx.burst(w, fx("venomfang"), c.add(0, 0.6, 0), 25, 1.4);
            if (age % 20 == 0) {
                for (LivingEntity e : around(w, p, c, 3)) {
                    effect(e, StatusEffects.POISON, 60, 1);
                    effect(e, StatusEffects.WEAKNESS, 60, 0);
                }
            }
            return age < 120;
        });
        return true;
    }

    public static boolean riftDash(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        Vec3d dir = flatLook(p);
        Vec3d end = p.getPos();
        Set<LivingEntity> hit = new HashSet<>();
        // Walk forward and stop before the first wall.
        for (int i = 1; i <= 14; i++) {
            Vec3d next = p.getPos().add(dir.multiply(i * 0.5));
            if (!fits(w, p, next)) break;
            end = next;
            hit.addAll(around(w, p, next, 1));
        }
        if (end.equals(p.getPos())) return false;
        Fx.line(w, fx("voidedge"), p.getPos().add(0, 1, 0), end.add(0, 1, 0));
        p.requestTeleport(end.x, end.y, end.z);
        hit.forEach(e -> hurt(p, e, 8));
        Fx.sound(w, end, SoundEvents.ENTITY_ENDERMAN_TELEPORT, 0.6f);
        return true;
    }

    public static boolean crimsonFeast(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        List<LivingEntity> targets = cone(w, p, 4);
        if (targets.isEmpty()) return false;
        float healing = 0;
        for (LivingEntity e : targets) {
            float before = e.getHealth();
            hurt(p, e, 8);
            healing += Math.max(0, before - e.getHealth()) * 0.5f;
            Fx.line(w, fx("bloodthirst"), e.getEyePos(), p.getEyePos());
        }
        p.heal(Math.min(8, healing));
        Fx.sound(w, p.getPos(), SoundEvents.ENTITY_PLAYER_ATTACK_SWEEP, 0.6f);
        return true;
    }

    public static boolean updraft(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        for (LivingEntity e : around(w, p, p.getPos(), 4)) {
            hurt(p, e, 3);
            push(e, new Vec3d(0, 1.1, 0));
        }
        push(p, flatLook(p).multiply(0.4).add(0, 1.2, 0));
        effect(p, StatusEffects.SLOW_FALLING, 100, 0);
        for (int i = 0; i < 4; i++) Fx.ring(w, fx("gale_glaive"), p.getPos().add(0, i * 0.7, 0), 1.5 + i * 0.5);
        Fx.sound(w, p.getPos(), SoundEvents.ENTITY_BREEZE_SHOOT, 1f);
        return true;
    }

    public static boolean starfall(ServerWorld w, ServerPlayerEntity p, ItemStack s) {
        HitResult aim = p.raycast(24, 1f, false);
        if (aim.getType() == HitResult.Type.MISS) return false;
        Vec3d c = aim.getPos();
        Tasks.add(age -> {
            if (age % 3 == 0) Fx.ring(w, fx("starfall"), c.add(0, 0.2, 0), 4);
            Fx.burst(w, fx("starfall"), c.add(0, 15 - age * 0.5, 0), 12, 0.4);
            if (age < 30) return true;
            Fx.burst(w, fx("starfall"), c.add(0, 1, 0), 150, 2);
            Fx.sound(w, c, SoundEvents.ENTITY_DRAGON_FIREBALL_EXPLODE, 0.6f);
            // Entity damage only: terrain is never destroyed.
            for (LivingEntity e : around(w, p, c, 4)) {
                hurt(p, e, 14);
                push(e, e.getPos().subtract(c).normalize().multiply(0.9).add(0, 0.5, 0));
            }
            return false;
        });
        return true;
    }
}
