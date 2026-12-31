package dev.relic;

import java.util.List;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.tooltip.TooltipType;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;

public class WeaponItem extends Item {
    public final Weapons.Spec spec;

    public WeaponItem(Weapons.Spec spec, Settings settings) {
        super(settings);
        this.spec = spec;
    }

    @Override
    public boolean postHit(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        if (spec.id().equals("soulreaper_scythe") && !target.isAlive()) Abilities.addSoul(stack);
        return true;
    }

    @Override
    public void postDamageEntity(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        stack.damage(1, attacker, EquipmentSlot.MAINHAND);
    }

    @Override
    public int getEnchantability() {
        return 14;
    }

    @Override
    public void appendTooltip(ItemStack stack, TooltipContext context, List<Text> tooltip, TooltipType type) {
        tooltip.add(Text.translatable(getTranslationKey() + ".ability").formatted(Formatting.GOLD));
        tooltip.add(Text.translatable(getTranslationKey() + ".desc").formatted(Formatting.GRAY));
        tooltip.add(Text.translatable("tooltip.relicarms.cooldown", spec.cooldownSeconds()).formatted(Formatting.DARK_AQUA));
        if (spec.id().equals("soulreaper_scythe")) {
            tooltip.add(Text.translatable("tooltip.relicarms.souls", Abilities.souls(stack)).formatted(Formatting.AQUA));
        }
    }
}
