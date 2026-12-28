"""Picture size, kart state and startup of Crash Team Racing Nitro-Fueled 1.0.15."""

from nso_asm import ADRP, B, BL


# Picture size. Graphics::igNxGraphicsDevice::activate writes 1280x720 as one 64-bit constant (width | height << 32). The stub gives 1280 x the host's render scale
# (state +0x10, up to 2.0) and that width x the screen's height / width (state +0x48, a float; 0 = 16:9).
def picture_size(ctx):
    here, emit = ctx.here, ctx.emit
    for at, movk, what in ((0x15a7a58, 0x15a7a5c, 'back buffer'),):
        ctx.site(at, '08a080d2'); ctx.site(movk, '085ac0f2')   # mov x8,#0x500; movk x8,#0x2d0,lsl #32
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
    ctx.render_scale = 2



# The player's kart, for the touch keys (dm/ios/Sources/DmGamepad.m): CKartControllerComponent updates each kart once per game frame, in onBehaviorUpdate while it drives and in
# onImmobileBehaviorUpdate before the start; both ask CPlayerManager::isLocalPlayer(actor). The stub makes the same call and, for the player's kart, writes the state page:
# +0x60 update count, +0x64 1 before the start / 2 driving / 3 drifting, +0x68 float turbo gauge 0 to 1 (getDriftBoostTimeRatio), +0x6c float gauge value the turbo works from,
# +0x70 turbos asked for in this drift. It changes nothing in the game.
def player_kart(ctx):
    here, emit = ctx.here, ctx.emit
    IS_LOCAL, RATIO = 0xc1c010, 0xed4d50
    for at, old, driving in ((0xe91630, '782af697', 1), (0xec73d4, '0f53f597', 0)):
        ctx.site(at, old)                  # bl isLocalPlayer
        start = here()
        emit(0xa9be7bfd)                   # stp x29,x30,[sp,#-0x20]!
        emit(0x910003fd)                   # mov x29,sp
        emit(0xfd000be8)                   # str d8,[sp,#0x10]
        emit(BL(here(), IS_LOCAL))
        emit(0x36000000 | (108 if driving else 40) >> 2 << 5)   # tbz w0,#0,out
        if driving:
            emit(0xaa1303e0)               # mov x0,x19
            emit(BL(here(), RATIO))        # s0
        else: emit(0x1e2703e0)             # fmov s0,wzr
        emit(ADRP(16, here(), ctx.state))
        for w in (0xbd006a00,              # str s0,[x16,#0x68]
                  0x52800031 if not driving else 0x52800051):   # mov w17,#1 / #2
            emit(w)
        if driving:
            for w in (0xb940e268,          # ldr w8,[x19,#0xe0]        drift state
                      0x51000d08,          # sub w8,w8,#3
                      0x7100091f,          # cmp w8,#2                 isDrifting
                      0x1a912631,          # cinc w17,w17,lo
                      0xb940ee68,          # ldr w8,[x19,#0xec]        turbos asked for
                      0xb9007208,          # str w8,[x16,#0x70]
                      0xf9405e68,          # ldr x8,[x19,#0xb8]        the kart's data handle, read only when it holds a plain pointer
                      0xb4000128,          # cbz x8,+36
                      0xb9400109,          # ldr w9,[x8]
                      0xf264053f,          # tst x9,#0x30000000
                      0x540000c1,          # b.ne +24
                      0xf9401508,          # ldr x8,[x8,#0x28]
                      0xb4000088,          # cbz x8,+16
                      0xf9405508,          # ldr x8,[x8,#0xa8]
                      0xbd402500,          # ldr s0,[x8,#0x24]
                      0xbd006e00):         # str s0,[x16,#0x6c]
                emit(w)
        for w in (0xb9006611,              # str w17,[x16,#0x64]
                  0xb9406208,              # ldr w8,[x16,#0x60]
                  0x11000508,              # add w8,w8,#1
                  0xb9006208,              # str w8,[x16,#0x60]
                  0x52800020):             # mov w0,#1
            emit(w)
        for w in (0xfd400be8,              # out: ldr d8,[sp,#0x10]
                  0xa8c27bfd,              # ldp x29,x30,[sp],#0x20
                  0xd65f03c0):             # ret
            emit(w)
        ctx.put(at, [BL(at, start)], "the player's kart: state for the touch keys (state +0x60 to +0x70)")


# The main menu opens "no Internet connection" with CGuiNodes::openDialogNoOptions when it has slid in, at every start. The first call only tells the script
# that the notice was closed, which gives the menu its controls; later ones open theirs (state +0x74: the first call was made).
def network_notice(ctx):
    here, emit = ctx.here, ctx.emit
    at = 0x941790
    ctx.site(at, 'ff4302d1')     # sub sp,sp,#0x90
    start = here(); emit(ADRP(16, here(), ctx.state))
    for w in (0xb9407611,   # ldr w17,[x16,#0x74]
              0x350000b1,   # cbnz w17,+20
              0x52800031,   # mov w17,#1
              0xb9007611,   # str w17,[x16,#0x74]
              0xaa0703e0):  # mov x0,x7                  the script's "closed" delegate
        emit(w)
    emit(B(here(), 0x903860))                              # Vsc::igVscDelegate::call() const
    emit(0xd10243ff)                                       # sub sp,sp,#0x90
    emit(B(here(), at + 4))
    ctx.put(at, [B(at, start)], 'startup: the main menu opens without the no-Internet notice')


def all_stubs(ctx):
    picture_size(ctx); player_kart(ctx); network_notice(ctx)


FRAME_STEP = {'1c689518406930512c13ddf4217e7676': all_stubs}

CUTS = {
    '1c689518406930512c13ddf4217e7676': [
        (0x905440, 'f70f1cf8f65701a9', 'e0031f2ac0035fd6', 'startup: the language comes from the console setting, no language page'),
    ],
}
