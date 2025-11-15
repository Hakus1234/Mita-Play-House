

default fucked_ex = True
define gallery_pics_tuple = (


    )

define gallery_scenes_tuple = ( 
    ('gallery1', 'cap0_68',  __('Continue the story')),
    ('gallery2', 'cap1_23',  __('Lick Mita')),
    ('gallery3', 'cap1_32',  __('Do not lick Mita')),
    ('gallery4', 'cap1_58',  __('Open the closet')),
    ('gallery5', 'cap1_123',  __('Stay with Mita')),




    )

init python:
    for i in gallery_scenes_tuple:
        assert len(i) == 3 

    for i in gallery_pics_tuple:
        assert len(i) == 2 

label prolog_kostyl:
    call prolog from _call_prolog_1
    return


default gallerytojumplabel = None

label gallerymegakostyl:
    stop music fadeout 1.0
    call expression gallerytojumplabel from _call_expression
    play music "audio/main_menu.mp3" fadeout 1.0 fadein 1.0
    scene black with fade
    $ renpy.end_replay()



screen scene_window(image_tmp, label_tmp, line, level, needed_scene_labels=[]):
    $ needed_scene_seen = True
    for scene_label in needed_scene_labels:
        if renpy.seen_label(scene_label) is not True:
            $ needed_scene_seen = False
    if needed_scene_seen is True or persistent.patreon_mode:
        use scene_button(image_tmp, label_tmp, line, level)
    else:
        use locked_button(image_tmp, label_tmp, line, level)

screen scene_button(image_tmp, label_tmp, line, level):
    frame:
        xsize frame_width
        ysize frame_high
        xpos (frame_width + renpy.random.randint(1, 30)) * line
        ypos (frame_high + renpy.random.randint(1, 30)) * level
        has button

        add AlphaMask(im.FactorScale(renpy.display.image.images.get((image_tmp,), None), size_multiplayer), im.FactorScale("gui/button/slot_mask.png", (size_multiplayer * 5)))
        if renpy.seen_label(label_tmp):
            action Confirm(_("You want to start a scene you've already seen?"), yes=Function(Function(renpy.call_replay, label='gallerymegakostyl', scope={'gallerytojumplabel': label_tmp})))
            vbox:
                pos 240,110
                add im.FactorScale('images/check.png', size_multiplayer)
        else:
            action Function(renpy.call_replay, label='gallerymegakostyl', scope={'gallerytojumplabel': label_tmp})
        at slot_hover_transform




screen locked_button(image_tmp, label_tmp, line, level):
    frame:
        xsize frame_width
        ysize frame_high
        xpos (frame_width + renpy.random.randint(5, 20)) * line
        ypos (frame_high + renpy.random.randint(5, 20)) * level
        has button
        add AlphaMask(im.FactorScale(im.Composite((1920, 1080), (0, 0), renpy.display.image.images.get((image_tmp,), None),(0, 0), im.MatrixColor(LOCKED, im.matrix.opacity(.7))), size_multiplayer),im.FactorScale("gui/button/slot_mask.png", (size_multiplayer * 5)))
        action NullAction()


init -5 python:
    PLACEHOLDER = 'images/dead_bg.png'
    LOCKED = 'images/gallery_locked.png'

    size_multiplayer = 0.15

    LINES = 3
    ROWS = 3
    frame_width = int(2084 * size_multiplayer)
    frame_high = int(1226 * size_multiplayer)

    img_w = 1920

    center_x = 200


style label_tmp:
    font "fonts/DejaVuSans.ttf"
    color "657CD5"

screen gallery1():
    tag menu
    add "images/electricity_bg.webp"
    use game_menu('')
    text "{size=50}Choose your scene{/size}" xalign 0.5 style "label_tmp" ypos 30
    viewport:
        xpos 400
        ypos 100

        area (0, 0, 1340, 1080)
        child_size (1340, 1180)

        mousewheel True
        draggable True
        has fixed
        ypos 100


        box_wrap True

        $ image_tmp = 'cap1_bg_115'
        $ label_tmp = "cap1"
        use scene_window(image_tmp, label_tmp, 1, 0, ["cap1"])
        $ image_tmp = 'cap2_15'
        $ label_tmp = "cap2"
        use scene_window(image_tmp, label_tmp, 2, 1)
        $ image_tmp = 'cap3_17'
        $ label_tmp = "cap3"
        use scene_window(image_tmp, label_tmp, 3, 1)
        $ image_tmp = 'cap3_17'
        $ label_tmp = "cap3"
        use scene_window(image_tmp, label_tmp, 0, 2, ["cap14"])


screen gallery():
    tag menu
    python:
        PLACEHOLDER = 'images/dead_bg.png'
        LOCKED = 'images/gallery_locked.png'

        LINES = 2
        ROWS = 2
        img_w = 1920

    default page = 0
    default pages = ((len(gallery_scenes_tuple) - 1) // (LINES * ROWS))


    use game_menu(''):
        fixed:
            ypos 150
            grid ROWS LINES:
                xalign 0.5
                yalign 0.5
                xfill True
                yfill True

                for i in range(page * LINES * ROWS, (page + 1) * LINES * ROWS):

                    if i < len(gallery_scenes_tuple):
                        frame:
                            $ active = renpy.seen_label(gallery_scenes_tuple[i][0])
                            button:
                                if active or persistent.patreon_mode:
                                    action Function(renpy.call_replay, label='gallerymegakostyl', scope={'gallerytojumplabel' : gallery_scenes_tuple[i][0]})
                                    add AlphaMask(im.FactorScale(renpy.display.image.images.get((gallery_scenes_tuple[i][1],), None), (1920 / (ROWS * 2))/img_w), im.FactorScale("gui/button/slot_mask.png", (1920 / (ROWS * 2))/384))

                                    at slot_hover_transform

                                else:
                                    add AlphaMask(im.FactorScale(im.Composite((1920, 1080), (0,0), renpy.display.image.images.get((gallery_scenes_tuple[i][1],), None), (0,0), im.MatrixColor(LOCKED, im.matrix.opacity(.7))), (1920 / (ROWS * 2))/img_w), im.FactorScale("gui/button/slot_mask.png", (1920 / (ROWS * 2))/384))
                                    action NullAction()
                                    tooltip gallery_scenes_tuple[i][2]

                    else:
                        frame:
                            background Solid("#0000ff00")




        hbox:
            style_prefix "page"
            xalign 0.4
            yalign 1.0
            spacing gui.page_spacing


            textbutton "<":
                if page > 0:
                    action SetScreenVariable('page', page - 1)

            for i in range(pages + 1):
                textbutton str(i + 1):
                    if i != page:
                        action SetScreenVariable('page', i)

            textbutton ">":
                if page < pages:
                    action SetScreenVariable('page', page + 1)




    $ tooltip = GetTooltip()
    if tooltip:
        nearrect:
            focus "tooltip"
            has frame
            background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
            text tooltip




screen gallery_picture_view(pics):
    modal True
    imagebutton:
        align (.5,.5)
        idle pics[0]
        if len(pics) == 1:
            action Hide('gallery_picture_view', transition=dissolve)
        else:
            action Show('gallery_picture_view', transition=dissolve, pics = pics[1:])
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
