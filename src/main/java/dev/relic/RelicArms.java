package dev.relic;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.fabricmc.fabric.api.networking.v1.ServerPlayNetworking;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.util.Identifier;

public class RelicArms implements ModInitializer {
    public static final String ID = "relicarms";

    public static Identifier id(String path) {
        return Identifier.of(ID, path);
    }

    @Override
    public void onInitialize() {
        Weapons.register();
        PayloadTypeRegistry.playC2S().register(AbilityPayload.ID, AbilityPayload.CODEC);
        // The packet carries no data: the server decides everything from its own state.
        ServerPlayNetworking.registerGlobalReceiver(AbilityPayload.ID, (payload, context) -> activate(context.player()));
        ServerTickEvents.END_SERVER_TICK.register(server -> Tasks.tick());
        ServerLifecycleEvents.SERVER_STOPPED.register(server -> Tasks.clear());
    }

    private static void activate(ServerPlayerEntity player) {
        if (!player.isAlive() || player.isSpectator()) return;
        ItemStack stack = player.getMainHandStack();
        if (!(stack.getItem() instanceof WeaponItem weapon)) return;
        if (player.getItemCooldownManager().isCoolingDown(weapon)) return;
        // An ability returns false when it had nothing to act on, so no cooldown is spent.
        if (weapon.spec.ability().use(player.getServerWorld(), player, stack)) {
            player.getItemCooldownManager().set(weapon, weapon.spec.cooldownSeconds() * 20);
            stack.damage(2, (PlayerEntity) player, net.minecraft.entity.EquipmentSlot.MAINHAND);
        }
    }
}
