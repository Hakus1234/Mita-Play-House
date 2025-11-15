
transform main_menu_nav_transform:
    subpixel True alpha .75
    on hover:
        alpha 1.00
        linear 0.25 zoom 1.25
    on idle:
        easein .2 alpha .75
        linear 0.25 zoom 1.0
transform slot_hover_transform:
    subpixel True alpha 1.00
    on hover:
        easein .2 alpha 1.00

    on idle:
        easein .2 alpha .6



transform confirm_window_transform:
    subpixel True alpha .00 yoffset 45
    easein_quint .45 alpha 1.00 yoffset 0
    on hide:
        easein .15 alpha .00 yoffset -35
transform confirm_window_overlay_fade:
    alpha .00
    easein .15 alpha .6
    on hide:
        easein .15 alpha .00
transform notify_transform:
    subpixel True alpha .00 xoffset -45
    easein_quint .45 alpha 1.00 xoffset 0
    on hide:
        easein .15 alpha .00 xoffset -35
transform choice_button_transform:
    subpixel True alpha .00 yoffset 25
    easein_quint .45 alpha .8 yoffset 0
    on hide:
        easein .15 alpha .00 yoffset -15
    on hover:
        easein .15 alpha 1.00
define eye_open = ImageDissolve("eye.jpg", 2.0, 50 , reverse=False)
define eye_close = ImageDissolve("eye.jpg", 2.0, 50, reverse=True)


define eye_blink = MultipleTransition([
    False, ImageDissolve("eye.jpg", 0.1, 50, reverse=True), "black_bg.webp", 
    Pause(0.1),
    "black_bg.webp", ImageDissolve("eye.jpg", 0.1, 50 , reverse=False),
    True])




define rflash = Fade(.05, 0.02, .20, color="#f10f0f")



define electro = ImageDissolve("electro.png", 0.8, ramplen=256)

define wflash = Fade(.05, 0.1, .20, color="#ffffff")
define gflash = Fade(.05, 0.1, .20, color="#DCDCDC")

image nostalgia = im.AlphaMask("nostalgia_alpha.png","nostalgia_alpha.png", alpha = 0.1)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
