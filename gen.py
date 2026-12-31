import json, os, math, sys
sys.path.insert(0,"."); import art_gen as art
from PIL import Image, ImageDraw
R='src/main/resources/'; A=R+'assets/relicarms/'; D=R+'data/'
def put(p,o):
    os.makedirs(os.path.dirname(p) or '.',exist_ok=True)
    open(p,'w').write(o if isinstance(o,str) else json.dumps(o,indent=2))
I={'I':'iron_ingot','S':'stick','G':'gold_ingot','D':'diamond','N':'netherite_ingot','B':'blaze_rod','P':'packed_ice','H':'heart_of_the_sea',
 'C':'prismarine_shard','L':'leather','W':'iron_bars','A':'amethyst_shard','E':'ender_pearl','O':'obsidian','K':'iron_block','Q':'quartz',
 'U':'copper_ingot','R':'lightning_rod','F':'spider_eye','M':'slime_ball','T':'echo_shard','X':'ghast_tear','Z':'redstone_block','V':'breeze_rod','Y':'nether_star','J':'oak_log','n':'iron_nugget'}
# id, name, total damage, attack speed, durability, cooldown, extra reach, method, ability, description, pattern, particle colour
W=[
('gravemaw','Gravemaw Morningstar',10,1.0,600,10,0,'spikeBurst','Spike Burst','7 damage and Wither in 4.5 blocks.',['nIn','IKI',' S '],(190,40,50)),
('aurora_axe','Aurora Frostcleaver',11,0.9,1200,14,0.5,'glacialNova','Glacial Nova','Expanding ice ring: 5 damage, slow and freeze.',['DPD','PSP',' S '],(130,230,255)),
('tidecaller','Tidecaller Trident',9,1.2,1100,8,1.0,'tidalLance','Tidal Lance','Piercing water wave. Stronger when wet.',['CCC',' H ',' S '],(40,140,230)),
('barbed_bat','Barbed Slugger',8,1.3,300,7,0,'homeRun','Home Run','Launches enemies in front of you.',[' WI',' JW','S  '],(210,210,215)),
('ironthorn','Ironthorn Maul',9,1.0,500,18,0,'thornGuard','Thorn Guard','5s of Resistance; thorns hit nearby foes.',['nIn','nJn',' J '],(150,150,160)),
('prism_karambit','Prism Karambit',5,2.6,500,9,0,'prismStep','Prism Step','Teleport behind a target and backstab.',[' AA','A  ','LE '],(210,110,255)),
('runeforged_hammer','Runeforged Warhammer',13,0.7,1500,15,0.3,'earthbreaker','Earthbreaker','Ground shockwave that throws foes upward.',['KDK','KSK',' S '],(225,225,235)),
('soulreaper_scythe','Soulreaper Scythe',8,1.1,1000,6,0.8,'soulHarvest','Soul Harvest','Kills store up to 10 souls. Spend them to heal and blast.',['TTT','  S',' S '],(60,240,200)),
('cinderbrand','Cinderbrand',10,1.0,1100,12,0.4,'eruption','Eruption','A line of fire bursts.',[' D ','BDB',' B '],(255,130,20)),
('stormpike','Stormpike',8,1.3,800,12,1.2,'chainLightning','Chain Lightning','Arcs through up to 5 enemies.',[' R ',' U ',' U '],(255,240,80)),
('venomfang','Venomfang',6,2.0,450,14,0,'venomCloud','Venom Cloud','Lingering cloud of Poison and Weakness.',[' FI',' MF','S  '],(100,220,50)),
('voidedge','Voidedge Katana',8,1.7,1561,8,0.2,'riftDash','Rift Dash','Blink forward, cutting everyone on the way.',['  D',' O ','E  '],(130,70,220)),
('bloodthirst','Bloodthirst Cleaver',9,1.2,700,10,0,'crimsonFeast','Crimson Feast','Cleave ahead and heal from damage dealt.',['ZI ','ZI ',' S '],(230,20,40)),
('gale_glaive','Galewind Glaive',8,1.4,750,11,1.0,'updraft','Updraft','Leap skyward, lifting nearby foes.',[' VI',' V ','S  '],(200,255,230)),
('starfall','Starfall Scepter',9,0.9,2031,30,0.3,'starfall','Starfall','Aimed meteor: 14 damage in 4 blocks.',[' Y ','GNG',' B '],(255,200,120)),
]
OUT=(22,18,28,255)
def C(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
M,L,K=C('8d939e'),C('d9dee6'),C('484c58'); WD,WL=C('5b3a24'),C('80593a'); G,Gd=C('f2c14e'),C('a87420')
def px(k,u,v):
    a=abs(v); shaft=lambda lo,hi,c=WD,c2=WL,w=1.0: (c if int(u/3)%2 else c2) if lo<=u<=hi and a<=w else None
    d=lambda cu,cv=0: math.hypot(u-cu,v-cv)
    if k=='gravemaw':
        r=d(32)
        if r<6: return L if d(34,-2)<2 else K if r>3.5 else M
        if r<10.5 and abs(math.sin(math.atan2(v,u-32)*4))<(10.5-r)/9: return L
        if 25<u<27 and a<2.5: return M
        return C('b9a98a') if 5<u<15 and a<1.3 and int(u)%2 else shaft(2,27)
    if k=='aurora_axe':
        b=math.hypot(u-29,a-2)
        if 2.5<a and b<10 and d(29,0)>5: return C('f4ffff') if b>7.5 else C('4aa8f0') if (int(u)+int(v))%5 else C('bfeaff')
        if 23<u<41 and a<(2 if u<36 else (41-u)/2.5): return L
        if d(3)<2.5: return C('7df5ff')
        return shaft(4,25,C('2f66b8'),C('69a7e8'))
    if k=='tidecaller':
        for o,top in ((0,43),(-6,37),(6,37)):
            if 27<u<=top and abs(v-o)<=(1.0 if u<top-4 else (top-u)/1.3): return C('9ff0e6') if u>top-4 else C('35b7b0')
        if 25<=u<=28 and a<=7: return C('1f7f8c')
        return shaft(3,25,C('175e6e'),C('2a95a0')) or (G if d(3)<2.3 else None)
    if k=='barbed_bat':
        w=1.0+max(0,u-12)/9
        if 12<u<38 and w<a<w+2.5 and int(u)%4==0: return L
        if 3<u<=40 and a<=w:
            if u<11: return K if int(u)%2 else C('22222a')
            return M if u>18 and (int(u+v*2))%6==0 else C('2b2522') if v>0 else C('453b36')
    if k=='ironthorn':
        if 20<u<39 and 3.6<a<7.5 and abs((u%5)-2.5)<(7.5-a)/2.2: return L
        if 39<=u<43 and a<3: return M
        if 18<u<39 and a<=3.6: return K if v>1 else C('5e6270') if v>-1 else M
        return shaft(3,18,C('1d1d24'),C('45454f'))
    if k=='prism_karambit':
        hues=['ff5fa2','ffb04f','e8ff6a','5fffc8','5fb8ff','b57cff']
        if 2.5<d(7)<5: return M
        if 11<=u<=21 and a<=2.8: return K if int(u)%3 else C('15151c')
        if 21<u<37:
            c=((u-21)/16.0)**2*11
            if c-(37-u)/2.6-0.5<v<c+1.8: return C(hues[int((u+v)/2.5)%6])
    if k=='runeforged_hammer':
        if 24<u<35 and a<9:
            if a>5.5 and (int(u)%4==0 or int(a)%3==0) and 26<u<33: return L
            return M if (u>33 or a>8) else K if a>4 else C('5a5e6a')
        return shaft(3,24,C('1f2028'),C('3a3c48')) or (M if d(3)<2 else None)
    if k=='soulreaper_scythe':
        if 0>=v>-15:
            top=35-(v/6.5)**2
            w=5*(1+v/17)
            if top-w<u<top: return C('5cffd6') if u<top-w*0.55 else C('6a7a90')
        if d(35)<3: return C('b8fff0') if d(35)<1.5 else C('1fbf9a')
        return shaft(2,35,C('2a2230'),C('453650'))
    if k=='cinderbrand':
        if 13<u<43:
            w=min(3.6,(43-u)/2)+(1.3 if int(u)%6<2 and u<35 else 0)
            if a<=w: return C('fff08a') if a<0.8 else C('ff8a1c') if a<w-1.2 else C('a3200f')
        if 11<=u<=14 and a<7-(u-11): return G
        return shaft(4,11,C('3a1410'),C('6b2418')) or (C('ff5a1c') if d(3)<2 else None)
    if k=='stormpike':
        if 33<u<45 and a<min(u-33,45-u)*0.7: return C('fff6a0') if v<0 else C('e8bc20')
        if 27<u<=34 and abs(a-(3+(u%3)))<0.8: return C('fffbe0')
        return shaft(2,34,C('a0522d'),C('e0884a'))
    if k=='venomfang':
        if 14<u<40:
            c=math.sin((u-14)/4.5)*1.8
            if abs(v-c)<=min(2.2,(40-u)/3): return C('c6ff4a') if v<c else C('3f8f22')
        if 12<=u<=15 and a<5: return C('5b2a78')
        return shaft(5,12,C('24301c'),C('44582c')) or (C('9be22d') if d(4)<2 else None)
    if k=='voidedge':
        c=-((u-14)/29.0)**2*5
        if 15<u<44 and -1.6<v-c<min(1.8,(44-u)/2): return C('d7b4ff') if v-c>0.6 else C('2a1650')
        if 13<=u<=15.5 and a<3.5: return G
        return shaft(3,13,C('14101f'),C('7a3fd0'),1.3)
    if k=='bloodthirst':
        if 18<u<40 and -3<v<8 and not (u>35 and v>8-(u-35)*1.6):
            if d(35,0)<1.8: return None
            return C('e0203a') if v>5 else C('7a0f22') if v>2 else M
        return shaft(3,19,C('2b1a18'),C('5a2a26'),1.3)
    if k=='gale_glaive':
        if 29<u<44:
            c=math.sin((u-29)/15*math.pi)*-4
            if c-1<v<min(2.5,(44-u)/2): return C('eafff6') if v<c+1 else C('6fd6b4')
        if 26<u<=30 and a<4: return G
        return shaft(2,27,C('3f7f6c'),C('74b8a0'))
    if k=='starfall':
        r=d(35)
        if r<4: return C('fff7d0') if r<2 else C('ff9a5a')
        if r<10 and (a<10-r and abs(u-35)<1.2 or abs(u-35)<10-r and a<1.2): return C('ffe27a')
        if 6<r<7.6 and u<36: return Gd
        return shaft(2,31,C('3b2b52'),C('5d4580')) or (G if d(3)<2 else None)
    return None
def draw(k):
    im=Image.new('RGBA',(32,32)); P=im.load()
    for x in range(32):
        for y in range(32):
            c=px(k,(x+31-y)/1.414,(x-31+y)/1.414)
            if c: P[x,y]=c
    base=im.copy(); B=base.load()
    for x in range(32):
        for y in range(32):
            if not B[x,y][3] and any(0<=x+i<32 and 0<=y+j<32 and B[x+i,y+j][3] for i,j in((1,0),(-1,0),(0,1),(0,-1))): P[x,y]=OUT
    return im
SHAPE=['shard','flake','drop','square','square','shard','square','soul','flame','bolt','drop','shard','drop','flake','flame']
S={'shard':'...11.../..121.../..121.../.1221.../.121..../.121..../11....../........','flake':'...1..../.1.1.1../..121.../1122211./..121.../.1.1.1../...1..../........',
 'drop':'...1..../..11..../..121.../.12221../.12221../..111.../......../........','square':'......../.11111../.12221../.12221../.12221../.11111../......../........',
 'soul':'..111.../.12221../.1.2.1../.12221../..121.../...11.../....1.../........','flame':'...1..../..11..../..121.../.11221../.12221../.12221../..111.../........',
 'bolt':'....11../...12.../..12..../.12221../...21.../..21..../.11...../........'}
lang={'itemGroup.relicarms':'Relic Arms','key.relicarms.ability':'Weapon Ability','key.relicarms.inspect':'Inspect Weapon','category.relicarms':'Relic Arms',
 'tooltip.relicarms.cooldown':'Cooldown: %ss','tooltip.relicarms.souls':'Souls: %s/10','message.relicarms.no_souls':'No souls stored'}
specs=[];readme=[]
sheet=Image.new('RGBA',(5*256,3*256),(120,122,128,255))
for n,(k,name,dmg,spd,dur,cd,reach,m,ab,desc,pat,col) in enumerate(W):
    im,grip,span=art.render(k); os.makedirs(A+'textures/item',exist_ok=True); im.save(A+f'textures/item/{k}.png')
    sheet.alpha_composite(im.resize((256,256),Image.NEAREST),(n%5*256,n//5*256))
    put(A+f'models/item/{k}.json',{'parent':'minecraft:item/handheld','textures':{'layer0':f'relicarms:item/{k}'},'display':art.display(grip,span,art.SIZES[k][0])})
    pim=Image.new('RGBA',(8,8)); light=tuple((c+255)//2 for c in col)
    for y,row in enumerate(S[SHAPE[n]].split('/')):
        for x,ch in enumerate(row):
            if ch!='.': pim.putpixel((x,y),(col if ch=='1' else light)+(255,))
    os.makedirs(A+'textures/particle',exist_ok=True); pim.save(A+f'textures/particle/{k}.png')
    put(A+f'particles/{k}.json',{'textures':[f'relicarms:{k}']})
    keys=sorted(set(''.join(pat))-{' '})
    rid=f'relicarms:{k}'
    put(D+f'relicarms/recipe/{k}.json',{'type':'minecraft:crafting_shaped','category':'equipment','pattern':pat,'key':{c:{'item':'minecraft:'+I[c]} for c in keys},'result':{'id':rid,'count':1}})
    crit={'has_'+I[c]:{'trigger':'minecraft:inventory_changed','conditions':{'items':[{'items':'minecraft:'+I[c]}]}} for c in keys if c!='S'}
    crit['unlocked']={'trigger':'minecraft:recipe_unlocked','conditions':{'recipe':rid}}
    put(D+f'relicarms/advancement/recipes/{k}.json',{'parent':'minecraft:recipes/root','criteria':crit,'requirements':[list(crit)],'rewards':{'recipes':[rid]}})
    lang[f'item.relicarms.{k}']=name; lang[f'item.relicarms.{k}.ability']=ab; lang[f'item.relicarms.{k}.desc']=desc
    specs.append(f'        add(new Spec("{k}", {dmg}, {spd}f, {dur}, {cd}, {reach}, Abilities::{m}));')
    rows='\n'.join('    '+' | '.join(f'{I[c] if c!=" " else "-":^16}' for c in r) for r in pat)
    readme.append(f'## {name} (`{rid}`)\nabout {art.SIZES[k][0]} m long, {dmg} damage, {spd} attack speed, {dur} durability, +{reach} reach, {cd}s cooldown\n\n**{ab}:** {desc}\n\n```\n{rows}\n```\n')
put(A+'lang/en_us.json',lang)
put(D+'minecraft/tags/item/swords.json',{'replace':False,'values':['relicarms:'+w[0] for w in W]})
sheet.save('preview.png')
put('src/main/java/dev/relic/Weapons.java','''package dev.relic;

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
'''+'\n'.join(specs)+'''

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
''')
put('README.md','# Relic Arms (Fabric 1.21.1)\n\n**Not compiled or tested.** It was written without access to Minecraft or Fabric servers; only a Java syntax parse and resource checks were run.\n\n## Build\n- GitHub: push this folder to a repository, open Actions, run **build**, download the `relicarms-jar` artifact.\n- Local (JDK 21): `./gradlew build` (Windows: `gradlew.bat build`). The JAR lands in `build/libs/`.\n\nInstall it with Fabric Loader and Fabric API, on both server and client.\n\n## Controls\nHold a weapon in the main hand and press **R** (rebindable). Press **Y** in first person to inspect the weapon; attacking, using or switching cancels it. The cooldown shows as a shade over the item. Creative tab: Relic Arms.\nRecipes are in the recipe book once you pick up an ingredient. Recipe rows are shown as in the crafting grid.\n\n## Known limits\nCooldowns reset when you rejoin. Weapons use 128x128 textures on flat item models (not 3D), with held size based on real-world length. Abilities respect the PvP setting and your own pets.\n\n'+'\n'.join(readme))
