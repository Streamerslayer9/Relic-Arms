# Relic Arms (Fabric 1.21.1)

**Not compiled or tested.** It was written without access to Minecraft or Fabric servers; only a Java syntax parse and resource checks were run.

## Build
- GitHub: push this folder to a repository, open Actions, run **build**, download the `relicarms-jar` artifact.
- Local (JDK 21): `./gradlew build` (Windows: `gradlew.bat build`). The JAR lands in `build/libs/`.

Install it with Fabric Loader and Fabric API, on both server and client.

## Controls
Hold a weapon in the main hand and press **R** (rebindable). Press **Y** in first person to inspect the weapon; attacking, using or switching cancels it. The cooldown shows as a shade over the item. Creative tab: Relic Arms.
Recipes are in the recipe book once you pick up an ingredient. Recipe rows are shown as in the crafting grid.

## Known limits
Cooldowns reset when you rejoin. Weapons use 128x128 textures on flat item models (not 3D), with held size based on real-world length. Abilities respect the PvP setting and your own pets.

## Gravemaw Morningstar (`relicarms:gravemaw`)
about 1.2 m long, 10 damage, 1.0 attack speed, 600 durability, +0 reach, 10s cooldown

**Spike Burst:** 7 damage and Wither in 4.5 blocks.

```
      iron_nugget    |    iron_ingot    |   iron_nugget   
       iron_ingot    |    iron_block    |    iron_ingot   
           -         |      stick       |        -        
```

## Aurora Frostcleaver (`relicarms:aurora_axe`)
about 1.6 m long, 11 damage, 0.9 attack speed, 1200 durability, +0.5 reach, 14s cooldown

**Glacial Nova:** Expanding ice ring: 5 damage, slow and freeze.

```
        diamond      |    packed_ice    |     diamond     
       packed_ice    |      stick       |    packed_ice   
           -         |      stick       |        -        
```

## Tidecaller Trident (`relicarms:tidecaller`)
about 2.0 m long, 9 damage, 1.2 attack speed, 1100 durability, +1.0 reach, 8s cooldown

**Tidal Lance:** Piercing water wave. Stronger when wet.

```
    prismarine_shard | prismarine_shard | prismarine_shard
           -         | heart_of_the_sea |        -        
           -         |      stick       |        -        
```

## Barbed Slugger (`relicarms:barbed_bat`)
about 0.9 m long, 8 damage, 1.3 attack speed, 300 durability, +0 reach, 7s cooldown

**Home Run:** Launches enemies in front of you.

```
           -         |    iron_bars     |    iron_ingot   
           -         |     oak_log      |    iron_bars    
         stick       |        -         |        -        
```

## Ironthorn Maul (`relicarms:ironthorn`)
about 1.1 m long, 9 damage, 1.0 attack speed, 500 durability, +0 reach, 18s cooldown

**Thorn Guard:** 5s of Resistance; thorns hit nearby foes.

```
      iron_nugget    |    iron_ingot    |   iron_nugget   
      iron_nugget    |     oak_log      |   iron_nugget   
           -         |     oak_log      |        -        
```

## Prism Karambit (`relicarms:prism_karambit`)
about 0.3 m long, 5 damage, 2.6 attack speed, 500 durability, +0 reach, 9s cooldown

**Prism Step:** Teleport behind a target and backstab.

```
           -         |  amethyst_shard  |  amethyst_shard 
     amethyst_shard  |        -         |        -        
        leather      |   ender_pearl    |        -        
```

## Runeforged Warhammer (`relicarms:runeforged_hammer`)
about 1.3 m long, 13 damage, 0.7 attack speed, 1500 durability, +0.3 reach, 15s cooldown

**Earthbreaker:** Ground shockwave that throws foes upward.

```
       iron_block    |     diamond      |    iron_block   
       iron_block    |      stick       |    iron_block   
           -         |      stick       |        -        
```

## Soulreaper Scythe (`relicarms:soulreaper_scythe`)
about 1.8 m long, 8 damage, 1.1 attack speed, 1000 durability, +0.8 reach, 6s cooldown

**Soul Harvest:** Kills store up to 10 souls. Spend them to heal and blast.

```
       echo_shard    |    echo_shard    |    echo_shard   
           -         |        -         |      stick      
           -         |      stick       |        -        
```

## Cinderbrand (`relicarms:cinderbrand`)
about 1.5 m long, 10 damage, 1.0 attack speed, 1100 durability, +0.4 reach, 12s cooldown

**Eruption:** A line of fire bursts.

```
           -         |     diamond      |        -        
       blaze_rod     |     diamond      |    blaze_rod    
           -         |    blaze_rod     |        -        
```

## Stormpike (`relicarms:stormpike`)
about 2.3 m long, 8 damage, 1.3 attack speed, 800 durability, +1.2 reach, 12s cooldown

**Chain Lightning:** Arcs through up to 5 enemies.

```
           -         |  lightning_rod   |        -        
           -         |   copper_ingot   |        -        
           -         |   copper_ingot   |        -        
```

## Venomfang (`relicarms:venomfang`)
about 0.4 m long, 6 damage, 2.0 attack speed, 450 durability, +0 reach, 14s cooldown

**Venom Cloud:** Lingering cloud of Poison and Weakness.

```
           -         |    spider_eye    |    iron_ingot   
           -         |    slime_ball    |    spider_eye   
         stick       |        -         |        -        
```

## Voidedge Katana (`relicarms:voidedge`)
about 1.0 m long, 8 damage, 1.7 attack speed, 1561 durability, +0.2 reach, 8s cooldown

**Rift Dash:** Blink forward, cutting everyone on the way.

```
           -         |        -         |     diamond     
           -         |     obsidian     |        -        
      ender_pearl    |        -         |        -        
```

## Bloodthirst Cleaver (`relicarms:bloodthirst`)
about 0.5 m long, 9 damage, 1.2 attack speed, 700 durability, +0 reach, 10s cooldown

**Crimson Feast:** Cleave ahead and heal from damage dealt.

```
     redstone_block  |    iron_ingot    |        -        
     redstone_block  |    iron_ingot    |        -        
           -         |      stick       |        -        
```

## Galewind Glaive (`relicarms:gale_glaive`)
about 2.1 m long, 8 damage, 1.4 attack speed, 750 durability, +1.0 reach, 11s cooldown

**Updraft:** Leap skyward, lifting nearby foes.

```
           -         |    breeze_rod    |    iron_ingot   
           -         |    breeze_rod    |        -        
         stick       |        -         |        -        
```

## Starfall Scepter (`relicarms:starfall`)
about 1.4 m long, 9 damage, 0.9 attack speed, 2031 durability, +0.3 reach, 30s cooldown

**Starfall:** Aimed meteor: 14 damage in 4 blocks.

```
           -         |   nether_star    |        -        
       gold_ingot    | netherite_ingot  |    gold_ingot   
           -         |    blaze_rod     |        -        
```
