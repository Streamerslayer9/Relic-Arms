package dev.relic;

import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.server.network.ServerPlayerEntity;

@FunctionalInterface
public interface Ability {
    boolean use(ServerWorld world, ServerPlayerEntity player, ItemStack stack);
}
