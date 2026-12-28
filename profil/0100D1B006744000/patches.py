"""Picture size of Crash Bandicoot N. Sane Trilogy 1.0.0."""

from nso_asm import ADRP, B


# Picture size. The game writes 1280x720 as one 64-bit constant (width | height << 32) in three places: the back buffer in Graphics::igNxGraphicsDevice::activate, and the 3D views
# in the two halves of CRender::setGameRenderer, which take 854x480 when the console is handheld. The stub gives all three 1280 x the host's render scale (state +0x10, up to 2.0) and
# that width x the screen's height / width (state +0x48, a float; 0 = 16:9), and the 3D views no longer look at the operation mode. The field of view is horizontal, so a taller
# picture shows more above and below; the 2D interface spreads with the height.
def picture_size(ctx):
    here, emit = ctx.here, ctx.emit
    for at, movk, what in ((0x9edbc4, 0x9edbd0, 'back buffer'), (0x10bde8, 0x10bdec, '3D views (standard)'), (0x10be90, 0x10be94, '3D views (default)')):
        ctx.site(at, '085ac0d2'); ctx.site(movk, '08a080f2')   # mov x8,#0x2d0,lsl #32; movk x8,#0x500
        start = here(); emit(ADRP(16, here(), ctx.state))
        for w in (0xbd401210,   # ldr s16,[x16,#0x10]     render scale
                  0xbd404a12,   # ldr s18,[x16,#0x48]     height / width
                  0x1e202208,   # fcmp s16,#0.0
                  0x5400004c,   # b.gt +8
                  0x1e2e1010,   # fmov s16,#1.0
                  0x1e202248,   # fcmp s18,#0.0
                  0x5400006c,   # b.gt +12
                  0x52a7e211,   # mov w17,#0x3f100000     0.5625
                  0x1e270232,   # fmov s18,w17
                  0x52802811,   # mov w17,#320
                  0x1e220231,   # scvtf s17,w17
                  0x1e300a31,   # fmul s17,s17,s16
                  0x1e200230,   # fcvtns w16,s17          width / 4
                  0x1e220211,   # scvtf s17,w16
                  0x1e320a31,   # fmul s17,s17,s18
                  0x1e200231,   # fcvtns w17,s17          height / 4
                  0x531e7610,   # lsl w16,w16,#2
                  0x531e7631,   # lsl w17,w17,#2
                  0xaa118208):  # orr x8,x16,x17,lsl #32
            emit(w)
        emit(B(here(), at + 4))
        ctx.put(at, [B(at, start)], f'picture size: {what} from the host\'s render scale and screen shape (state +0x10, +0x48)')
        ctx.put(movk, [0xd503201f], f'picture size: {what}, the width is in the stub\'s result')
    for at in (0x10bde4, 0x10be8c):
        ctx.site(at, '81000054')   # b.ne: handheld, 854x480
        ctx.put(at, [0xd503201f], 'picture size: the 3D views keep the full size in handheld mode')
    ctx.render_scale = 2


FRAME_STEP = {'29e1a37d84227147a50a18d055fbb032': picture_size}
