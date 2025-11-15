init offset = -2









init python:
    gui.init(1920, 1080)


define config.default_language = "english"




define gui.name_text_outlines = [ (6, "#000000", 3, 3)]
define gui.dialogue_text_outlines = [ (3.5, "#000000", 2,2)]
define gui.text_outlines = [ (3, "#400040", 2, 2)]

$ config.default_text_cps = 99















define gui.accent_color = '#ffffff'


define gui.idle_color = '#eaeaea'



define gui.idle_small_color = '#aaaaaa'


define gui.hover_color = '#dacece'



define gui.selected_color = '#ffffff'


define gui.insensitive_color = '#8888887f'



define gui.muted_color = '#510028'
define gui.hover_muted_color = '#7a003d'


define gui.text_color = '#ffffff'
define gui.interface_text_color = '#ffffff'





define gui.text_font = "fonts/DejaVuSans.ttf"


define gui.name_text_font = "fonts/DejaVuSans.ttf"


define gui.interface_text_font = "fonts/DejaVuSans.ttf"


define gui.text_size = 34


define gui.name_text_size = 48


define gui.interface_text_size = 28


define gui.label_text_size = 26


define gui.notify_text_size = 30


define gui.title_text_size = 54





define gui.main_menu_background = "gui/main_menu.png"

init 3:
    if not renpy.emscripten:
        define gui.main_menu_background = Movie(play ="gui/main_menu.webm")

define gui.game_menu_background = "gui/game_menu.png"








define gui.textbox_height = 378



define gui.textbox_yalign = 1.0




define gui.name_xpos = .1
define gui.name_ypos = -20



define gui.name_xalign = .0



define gui.namebox_width = None
define gui.namebox_height = None



define gui.namebox_borders = Borders(5, 5, 5, 5)



define gui.namebox_tile = False





define gui.dialogue_xpos = 960
define gui.dialogue_ypos = 75


define gui.dialogue_width = 900



define gui.dialogue_text_xalign = 0.5








define gui.button_width = None
define gui.button_height = None


define gui.button_borders = Borders(6, 6, 6, 6)



define gui.button_tile = False


define gui.button_text_font = gui.interface_text_font


define gui.button_text_size = gui.interface_text_size


define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color



define gui.button_text_xalign = 0.0








define gui.radio_button_borders = Borders(50, 8, 6, 6)

define gui.check_button_borders = Borders(50, 8, 6, 6)

define gui.confirm_button_text_xalign = 0.5

define gui.page_button_borders = Borders(15, 6, 15, 6)

define gui.quick_button_borders = Borders(15, 6, 15, 0)
define gui.quick_button_text_size = 27
define gui.quick_button_text_idle_color = "#a60e0e"
define gui.quick_button_text_selected_color = "#153398"












define gui.choice_button_width = 1240
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(150, 8, 150, 8)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#cccccc"
define gui.choice_button_text_hover_color = "#ffffff"
define gui.choice_button_text_insensitive_color = "#6f5469"


init python:

    BRAZILIAN_FONT_PATH = "fonts/DejaVuSans.ttf"

    _default_gui_fonts = {
        "text": gui.text_font,
        "name": gui.name_text_font,
        "interface": gui.interface_text_font,
        "button": gui.button_text_font,
        "choice": gui.choice_button_text_font,
    }
    _default_style_font = style.default.font

    _brazilian_font_state = None

    def _set_gui_fonts(font_path):
        gui.text_font = font_path if font_path else _default_gui_fonts["text"]
        gui.name_text_font = font_path if font_path else _default_gui_fonts["name"]
        gui.interface_text_font = font_path if font_path else _default_gui_fonts["interface"]
        gui.button_text_font = font_path if font_path else _default_gui_fonts["button"]
        gui.choice_button_text_font = font_path if font_path else _default_gui_fonts["choice"]
        style.default.font = font_path if font_path else _default_style_font
        gui.rebuild()

    def _br_language_active():
        lang_pref = getattr(persistent, "lang", None)
        pref_lang = getattr(getattr(renpy, "game", None), "preferences", None)
        current_pref = getattr(pref_lang, "language", None) if pref_lang else None
        return (lang_pref == "brasileiro") or (current_pref == "brasileiro")

    def _sync_brazilian_fonts(force=False):
        global _brazilian_font_state
        active = _br_language_active()
        if not force and active == _brazilian_font_state:
            return
        font = BRAZILIAN_FONT_PATH if active else None
        _set_gui_fonts(font)
        _brazilian_font_state = active

    def _reset_brazilian_font_state():
        global _brazilian_font_state
        _brazilian_font_state = None
        _sync_brazilian_fonts(force=True)

    config.interact_callbacks.append(_sync_brazilian_fonts)
    config.after_load_callbacks.append(_reset_brazilian_font_state)
    config.start_callbacks.append(_reset_brazilian_font_state)

define gui.slot_button_width = 414
define gui.slot_button_height = 309
define gui.slot_button_borders = Borders(15, 15, 15, 15)
define gui.slot_button_text_size = 21
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color


define config.thumbnail_width = 384
define config.thumbnail_height = 216


define gui.file_slot_cols = 3
define gui.file_slot_rows = 2









define gui.navigation_xpos = 60


define gui.skip_ypos = 15


define gui.notify_ypos = 15


define gui.choice_spacing = 33


define gui.navigation_spacing = 6


define gui.pref_spacing = 15


define gui.pref_button_spacing = 0


define gui.page_spacing = 0


define gui.slot_spacing = 50


define gui.main_menu_text_xalign = 1.0








define gui.frame_borders = Borders(6, 6, 6, 6)


define gui.confirm_frame_borders = Borders(60, 60, 60, 60)


define gui.skip_frame_borders = Borders(24, 8, 75, 8)


define gui.notify_frame_borders = Borders(24, 8, 60, 8)


define gui.frame_tile = False











define gui.bar_size = 38
define gui.scrollbar_size = 18
define gui.slider_size = 38


define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False


define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.scrollbar_borders = Borders(6, 6, 6, 6)
define gui.slider_borders = Borders(6, 6, 6, 6)


define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.vslider_borders = Borders(6, 6, 6, 6)



define gui.unscrollable = "hide"







define config.history_length = 250



define gui.history_height = None



define gui.history_name_xpos = 233
define gui.history_name_ypos = 7
define gui.history_name_width = 233
define gui.history_name_xalign = 1.0


define gui.history_text_xpos = 255
define gui.history_text_ypos = 3
define gui.history_text_width = 1110
define gui.history_text_xalign = 0.0








define gui.nvl_borders = Borders(0, 15, 0, 30)



define gui.nvl_list_length = 6



define gui.nvl_height = 173



define gui.nvl_spacing = 15



define gui.nvl_name_xpos = 645
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 225
define gui.nvl_name_xalign = 1.0


define gui.nvl_text_xpos = 675
define gui.nvl_text_ypos = 12
define gui.nvl_text_width = 885
define gui.nvl_text_xalign = 0.0



define gui.nvl_thought_xpos = 360
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 1170
define gui.nvl_thought_xalign = 0.0


define gui.nvl_button_xpos = 675
define gui.nvl_button_xalign = 0.0







define gui.language = "unicode"






init python:



    @gui.variant
    def touch():
        
        gui.quick_button_borders = Borders(60, 21, 60, 0)



    @gui.variant
    def small():
        
        
        gui.text_size = 54
        gui.name_text_size = 78
        
        
        
        
        
        
        gui.textbox_height = 440
        gui.name_xpos = 0.05
        gui.dialogue_xpos = 960
        gui.dialogue_width = 1200
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        gui.file_slot_cols = 2
        gui.file_slot_rows = 2
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc



