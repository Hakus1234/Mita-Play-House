













define config.name = _("Mita's Playhouse")






define gui.show_name = True




define config.version = "1.0"





define gui.about = _p("""
""")






define build.name = "MitaPlayHouse"








define config.has_sound = True
define config.has_music = True
define config.has_voice = False













define config.main_menu_music = "audio/AI_Sexy.mp3"










define config.enter_transition = dissolve
define config.exit_transition = dissolve




define config.intra_transition = dissolve




define config.after_load_transition = None




define config.end_game_transition = None
















define config.window = "auto"






define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

init python:
    def replacement_show(*args, **kwargs):
        renpy.transition(Dissolve(0.5))
        return renpy.show(*args, **kwargs)
    config.show = replacement_show







default preferences.text_cps = 180





default preferences.afm_time = 15





default preferences.skip = True





default preferences.skip_unseen = True





default preferences.skip_after_choices = True





init 1 python:
    preferences.skip = True
    preferences.skip_unseen = True
















define config.save_directory = "Mita-1697914293"






define config.window_icon = "gui/window_icon.png"






init python:




















    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)



    build.classify('game/**.png', 'archive')
    build.classify('game/**.jpg', 'archive')
    build.classify('game/**.webp', 'archive')
    build.classify('game/**.avif', 'archive')
    build.classify('game/**.webm', 'archive')




    build.documentation('*.html')
    build.documentation('*.txt')
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
