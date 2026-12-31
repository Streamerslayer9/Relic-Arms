package dev.relic;

import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import net.fabricmc.fabric.api.itemgroup.v1.FabricItemGroup;
import net.fabricmc.fabric.api.particle.v1.FabricParticleTypes;
import net.minecraft.component.type.AttributeModifierSlot;
import net.minecraft.component.type.AttributeModifiersComponent;
import net.minecraft.entity.attribute.EntityAttributeModifier;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.item.Item;
import net.minecraft.item.ItemGroup;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.SimpleParticleType;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.text.Text;

public final class Weapons {
    public record Spec(String id, double damage, float speed, int durability, int cooldownSeconds, double reach, Ability ability) {}

    public static final List<WeaponItem> ALL = new ArrayList<>();
    public static final Map<String, SimpleParticleType> PARTICLES = new LinkedHashMap<>();

    static void register() {
        add(new Spec("gravemaw", 10, 1.0f, 600, 10, 0, Abilities::spikeBurst));
        add(new Spec("aurora_axe", 11, 0.9f, 1200, 14, 0.5, Abilities::glacialNova));
        add(new Spec("tidecaller", 9, 1.2f, 1100, 8, 1.0, Abilities::tidalLance));
        add(new Spec("barbed_bat", 8, 1.3f, 300, 7, 0, Abilities::homeRun));
        add(new Spec("ironthorn", 9, 1.0f, 500, 18, 0, Abilities::thornGuard));
        add(new Spec("prism_karambit", 5, 2.6f, 500, 9, 0, Abilities::prismStep));
        add(new Spec("runeforged_hammer", 13, 0.7f, 1500, 15, 0.3, Abilities::earthbreaker));
        add(new Spec("soulreaper_scythe", 8, 1.1f, 1000, 6, 0.8, Abilities::soulHarvest));
        add(new Spec("cinderbrand", 10, 1.0f, 1100, 12, 0.4, Abilities::eruption));
        add(new Spec("stormpike", 8, 1.3f, 800, 12, 1.2, Abilities::chainLightning));
        add(new Spec("venomfang", 6, 2.0f, 450, 14, 0, Abilities::venomCloud));
        add(new Spec("voidedge", 8, 1.7f, 1561, 8, 0.2, Abilities::riftDash));
        add(new Spec("bloodthirst", 9, 1.2f, 700, 10, 0, Abilities::crimsonFeast));
        add(new Spec("gale_glaive", 8, 1.4f, 750, 11, 1.0, Abilities::updraft));
        add(new Spec("starfall", 9, 0.9f, 2031, 30, 0.3, Abilities::starfall));

        Registry.register(Registries.ITEM_GROUP, RelicArms.id("weapons"), FabricItemGroup.builder()
                .displayName(Text.translatable("itemGroup.relicarms"))
                .icon(() -> new ItemStack(ALL.get(0)))
                .entries((context, entries) -> ALL.forEach(entries::add))
                .build());
    }

    private static void add(Spec spec) {
        AttributeModifiersComponent.Builder stats = AttributeModifiersComponent.builder()
                // Players have 1 base damage and 4 base attack speed.
                .add(EntityAttributes.GENERIC_ATTACK_DAMAGE, new EntityAttributeModifier(Item.BASE_ATTACK_DAMAGE_MODIFIER_ID,
                        spec.damage() - 1, EntityAttributeModifier.Operation.ADD_VALUE), AttributeModifierSlot.MAINHAND)
                .add(EntityAttributes.GENERIC_ATTACK_SPEED, new EntityAttributeModifier(Item.BASE_ATTACK_SPEED_MODIFIER_ID,
                        spec.speed() - 4, EntityAttributeModifier.Operation.ADD_VALUE), AttributeModifierSlot.MAINHAND);
        if (spec.reach() > 0) {
            stats.add(EntityAttributes.PLAYER_ENTITY_INTERACTION_RANGE, new EntityAttributeModifier(RelicArms.id("reach"),
                    spec.reach(), EntityAttributeModifier.Operation.ADD_VALUE), AttributeModifierSlot.MAINHAND);
        }
        WeaponItem item = new WeaponItem(spec, new Item.Settings().maxDamage(spec.durability()).attributeModifiers(stats.build()));
        ALL.add(Registry.register(Registries.ITEM, RelicArms.id(spec.id()), item));
        PARTICLES.put(spec.id(), Registry.register(Registries.PARTICLE_TYPE, RelicArms.id(spec.id()), FabricParticleTypes.simple()));
    }
}
