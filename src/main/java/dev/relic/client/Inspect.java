package dev.relic.client;

import dev.relic.WeaponItem;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.render.model.json.Transformation;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.item.ItemStack;
import net.minecraft.util.Arm;
import net.minecraft.util.Hand;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.RotationAxis;

/** First-person weapon inspect animation. Purely visual, so nothing is sent to the server. */
public final class Inspect {
    private static final int LENGTH = 70; // ticks (3.5 s)
    private static int age = -1;
    private static int slot;

    static void start(MinecraftClient client) {
        if (client.player == null || age >= 0) return;
        if (!(client.player.getMainHandStack().getItem() instanceof WeaponItem)) return;
        slot = client.player.getInventory().selectedSlot;
        age = 0;
    }

    static void stop() {
        age = -1;
    }

    static void tick(MinecraftClient client) {
        if (age < 0) return;
        if (client.isPaused()) return;
        // Attacking, using, or switching weapons cancels the animation.
        if (client.player == null || client.player.getInventory().selectedSlot != slot
                || !(client.player.getMainHandStack().getItem() instanceof WeaponItem)
                || client.options.attackKey.isPressed() || client.options.useKey.isPressed()
                || ++age >= LENGTH) {
            stop();
        }
    }

    public static void apply(MatrixStack matrices, ItemStack stack, Hand hand, float tickDelta) {
        MinecraftClient client = MinecraftClient.getInstance();
        if (age < 0 || hand != Hand.MAIN_HAND || client.player == null) return;
        if (!(stack.getItem() instanceof WeaponItem)) return;

        float t = MathHelper.clamp((age + tickDelta) / LENGTH, 0f, 1f);
        float raise = ease(t / 0.18f) * (1f - ease((t - 0.82f) / 0.18f)); // in, hold, out
        float flip = ease((t - 0.45f) / 0.15f) - ease((t - 0.74f) / 0.14f); // show the back, then return
        float sway = MathHelper.sin(t * MathHelper.TAU * 2f) * raise;

        boolean right = client.player.getMainArm() == Arm.RIGHT;
        float side = right ? 1f : -1f;
        Transformation view = client.getItemRenderer()
                .getModel(stack, client.world, client.player, 0).getTransformation().firstPersonRightHand;
        // Rotate around the middle of the weapon, not the hand, so long weapons stay on screen.
        float px = side * view.translation.x(), py = view.translation.y(), pz = view.translation.z();
        float big = Math.max(0f, view.scale.x() - 0.6f);

        matrices.translate(-0.34f * side * raise, 0.14f * raise, -0.7f * big * raise);
        matrices.translate(px, py, pz);
        matrices.multiply(RotationAxis.POSITIVE_Y.rotationDegrees(side * (78f * raise + 180f * flip + 8f * sway)));
        matrices.multiply(RotationAxis.POSITIVE_X.rotationDegrees(5f * sway));
        matrices.translate(-px, -py, -pz);
    }

    private static float ease(float x) {
        float c = MathHelper.clamp(x, 0f, 1f);
        return c * c * (3f - 2f * c);
    }
}
