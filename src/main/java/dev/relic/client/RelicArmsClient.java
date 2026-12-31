package dev.relic.client;

import dev.relic.AbilityPayload;
import dev.relic.Weapons;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.particle.v1.ParticleFactoryRegistry;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import org.lwjgl.glfw.GLFW;

public class RelicArmsClient implements ClientModInitializer {
    @Override
    public void onInitializeClient() {
        KeyBinding key = KeyBindingHelper.registerKeyBinding(new KeyBinding(
                "key.relicarms.ability", InputUtil.Type.KEYSYM, GLFW.GLFW_KEY_R, "category.relicarms"));
        KeyBinding inspect = KeyBindingHelper.registerKeyBinding(new KeyBinding(
                "key.relicarms.inspect", InputUtil.Type.KEYSYM, GLFW.GLFW_KEY_Y, "category.relicarms"));
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            Inspect.tick(client);
            while (inspect.wasPressed()) Inspect.start(client);
            while (key.wasPressed()) {
                if (client.player != null) {
                    Inspect.stop();
                    ClientPlayNetworking.send(new AbilityPayload());
                }
            }
        });
        Weapons.PARTICLES.values().forEach(type -> ParticleFactoryRegistry.getInstance().register(type,
                sprites -> (effect, world, x, y, z, vx, vy, vz) -> new PixelParticle(world, x, y, z, sprites)));
    }
}
