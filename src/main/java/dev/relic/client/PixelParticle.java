package dev.relic.client;

import net.minecraft.client.particle.ParticleTextureSheet;
import net.minecraft.client.particle.SpriteBillboardParticle;
import net.minecraft.client.particle.SpriteProvider;
import net.minecraft.client.world.ClientWorld;

public class PixelParticle extends SpriteBillboardParticle {
    PixelParticle(ClientWorld world, double x, double y, double z, SpriteProvider sprites) {
        super(world, x, y, z);
        this.velocityX = (random.nextDouble() - 0.5) * 0.04;
        this.velocityY = random.nextDouble() * 0.04;
        this.velocityZ = (random.nextDouble() - 0.5) * 0.04;
        this.maxAge = 10 + random.nextInt(10);
        this.scale = 0.1f + random.nextFloat() * 0.06f;
        this.collidesWithWorld = false;
        this.setSprite(sprites);
    }

    @Override
    public ParticleTextureSheet getType() {
        return ParticleTextureSheet.PARTICLE_SHEET_OPAQUE;
    }

    @Override
    public int getBrightness(float tint) {
        return 0xF000F0;
    }
}
