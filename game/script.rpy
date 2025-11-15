

default tmp1name = _("Voice 1")
default tmp2name = _("Voice 2")
define tmp1 = Character("[tmp1name]", color="#ffffff", what_color="#ffffff")

define tmp2 = Character("[tmp2name]", color="#ffffff", what_color="#ffffff")

define dev = Character(_("Developer"), color="#ffffff", what_color="#ffffff")



default tmp_nvl_name = _("Comentator")
define tmp_nvl = Character("[tmp_nvl_name]", color="#ffffff", what_color="#ffffff", kind=nvl)



init python:
    def get_character(name="mai"):
        if name == "mai":
            if persistent.mai_colored:
                
                return mai_color
            else:
                
                return mai_white
        elif name == "mita":
            if persistent.mita_colored:
                
                return mita_color
            else:
                
                return mita_white
        elif name == "mc":
            if persistent.mc_colored:
                
                return mc_color
            else:
                
                return mc_white
        elif name == "olivia":
            if persistent.olivia_colored:
                
                return olivia_color
            else:
                
                return olivia_white
        elif name == "lili":
            if persistent.lili_colored:
                
                return lili_color
            else:
                
                return lili_white
        elif name == "anna":
            if persistent.anna_colored:
                
                return anna_color
            else:
                
                return anna_white
        elif name == "diana":
            if persistent.diana_colored:
                
                return diana_color
            else:
                
                return diana_white
        elif name == "selena":
            if persistent.selena_colored:
                
                return selena_color
            else:
                
                return selena_white
        elif name == "saki":
            if persistent.saki_colored:
                
                return saki_color
            else:
                
                return saki_white
        elif name == "carl":
            if persistent.carl_colored:
                
                return carl_color
            else:
                
                return carl_white
        elif name == "client":
            if persistent.client_colored:
                
                return client_color
            else:
                
                return client_white
        elif name == "client":
            if persistent.client_colored:
                
                return client_color
            else:
                
                return client_white


default persistent.mai_colored = True
default mainame = _("mai")
default maicolor = "#de1a1a"
default maiwhatcolor = "#f5e2e2"
define mai_color = Character("[mainame]", who_prefix="{color=[maicolor]}", who_suffix="{/color}", what_prefix="{color=[maiwhatcolor]}", what_suffix="{/color}")
define mai_white = Character("[mainame]", who_prefix="{color=[maicolor]}", who_suffix="{/color}", color="ffffff")
default mai = get_character("mai")

default persistent.mita_colored = True
default mitaname = _("Mita")
default mitacolor = "#fb680d"
default mitawhatcolor = "#f8f2f0"
define mita_color = Character("[mitaname]", who_prefix="{color=[mitacolor]}", who_suffix="{/color}", what_prefix="{color=[mitawhatcolor]}", what_suffix="{/color}")
define mita_white = Character("[mitaname]", who_prefix="{color=[mitacolor]}", who_suffix="{/color}", color="ffffff")
default mita = get_character("mita")

default narrator = Character(what_text_align = 0.5)


default persistent.mc_colored = True
default mcname = __("Player")
default mccolor = "#6897dd"
default mcwhatcolor = "#bcb7d0"
define mc_color = Character("[mcname]", who_prefix="{color=[mccolor]}", who_suffix="{/color}", what_prefix="{color=[mcwhatcolor]}", what_suffix="{/color}")
define mc_white = Character("[mcname]", who_prefix="{color=[mccolor]}", who_suffix="{/color}", color="ffffff")
default mc = get_character("mc")

default persistent.victor_colored = True
default victorname = __("Victor")
default victorcolor = "#082920"
default victorwhatcolor = "#744337"
define victor_color = Character("[victorname]", who_prefix="{color=[victorcolor]}", who_suffix="{/color}", what_prefix="{color=[victorwhatcolor]}", what_suffix="{/color}")
define victor_white = Character("[victorname]", who_prefix="{color=[victorcolor]}", who_suffix="{/color}", color="ffffff")
default victor = get_character("victor")

default persistent.olivia_colored = True
default olivianame = __("Olivia")
default oliviacolor = "#b6dba1"
default oliviawhatcolor = "#d2e2ba"
define olivia_color = Character("[olivianame]", who_prefix="{color=[oliviacolor]}", who_suffix="{/color}", what_prefix="{color=[oliviawhatcolor]}", what_suffix="{/color}")
define olivia_white = Character("[olivianame]", who_prefix="{color=[oliviacolor]}", who_suffix="{/color}", color="ffffff")
default olivia = get_character("olivia")


default persistent.lili_colored = True
default liliname = __("Lili")
default lilicolor = "#d92323"
default liliwhatcolor = "#c6aab2"
define lili_color = Character("[liliname]", who_prefix="{color=[lilicolor]}", who_suffix="{/color}", what_prefix="{color=[liliwhatcolor]}", what_suffix="{/color}")
define lili_white = Character("[liliname]", who_prefix="{color=[lilicolor]}", who_suffix="{/color}", color="ffffff")
default lili = get_character("lili")

default persistent.anna_colored = True
default annaname = __("Anna")
default annacolor = "#688a86"
default annawhatcolor = "#afc7ac"
define anna_color = Character("[annaname]", who_prefix="{color=[annacolor]}", who_suffix="{/color}", what_prefix="{color=[annawhatcolor]}", what_suffix="{/color}")
define anna_white = Character("[annaname]", who_prefix="{color=[annacolor]}", who_suffix="{/color}", color="ffffff")
default anna = get_character("anna")

default persistent.diana_colored = True
default diananame = __("Diana")
default dianacolor = "#b9d52d"
default dianawhatcolor = "#a7c27f"
define diana_color = Character("[diananame]", who_prefix="{color=[dianacolor]}", who_suffix="{/color}", what_prefix="{color=[dianawhatcolor]}", what_suffix="{/color}")
define diana_white = Character("[diananame]", who_prefix="{color=[dianacolor]}", who_suffix="{/color}", color="ffffff")
default diana = get_character("diana")

default persistent.selena_colored = True
default selenaname = __("Selena")
default selenacolor = "#ae3232"
default selenawhatcolor = "#b45555"
define selena_color = Character("[selenaname]", who_prefix="{color=[selenacolor]}", who_suffix="{/color}", what_prefix="{color=[selenawhatcolor]}", what_suffix="{/color}")
define selena_white = Character("[selenaname]", who_prefix="{color=[selenacolor]}", who_suffix="{/color}", color="ffffff")
default selena = get_character("selena")


default persistent.saki_colored = True
default sakiname = __("Saki")
default sakicolor = "#b8c8f7"
default sakiwhatcolor = "#c1c0dd"
define saki_color = Character("[sakiname]", who_prefix="{color=[sakicolor]}", who_suffix="{/color}", what_prefix="{color=[sakiwhatcolor]}", what_suffix="{/color}")
define saki_white = Character("[sakiname]", who_prefix="{color=[sakicolor]}", who_suffix="{/color}", color="ffffff")
default saki = get_character("saki")
default slave = get_character("saki")


default persistent.carl_colored = True
default carlname = __("Carl")
default carlcolor = "#6a6363"
default carlwhatcolor = "#d8dfd8"
define carl_color = Character("[carlname]", who_prefix="{color=[carlcolor]}", who_suffix="{/color}", what_prefix="{color=[carlwhatcolor]}", what_suffix="{/color}")
define carl_white = Character("[carlname]", who_prefix="{color=[carlcolor]}", who_suffix="{/color}", color="ffffff")
default carl = get_character("carl")


default persistent.client_colored = False
default clientname = __("Client")
default clientcolor = "#faf5f5"
default clientwhatcolor = "#ccdacc"
define client_color = Character("[clientname]", who_prefix="{color=[clientcolor]}", who_suffix="{/color}", what_prefix="{color=[clientwhatcolor]}", what_suffix="{/color}")
define client_white = Character("[clientname]", who_prefix="{color=[clientcolor]}", who_suffix="{/color}", color="ffffff")
default client = get_character("client")






default persistent.lol = True
label after_load:

    $ mai = get_character("mai")
    $ mita = get_character("mita")
    $ mc = get_character("mc")
    $ victor = get_character("victor")




    $ olivia = get_character("olivia")

    $ lili = get_character("lili")
    $ anna = get_character("anna")
    $ diana = get_character("diana")

    $ selena = get_character("selena")
    $ saki = get_character("saki")
    $ carl = get_character("carl")
    $ client = get_character("client")

    return


default main_p_name = "Sender"
define main_p = Character("[main_p_name]", kind=nvl, image="nighten", callback=Phone_SendSound)

default sub_p_name = "Recipient"
define sub_p = Character("[sub_p_name]", kind=nvl, callback=Phone_ReceiveSound)

define config.adv_nvl_transition = None
define config.nvl_adv_transition = Dissolve(0.3)



default persistent.first_game_start = True

label change_to_white_text:

    $ mai = mai2
    return

label change_to_orig_text:
    $ mai = mai1


    return



label start:



    $ renpy.change_language(persistent.lang)
    call before_start from _call_before_start
    call choose_name from _call_choose_name
    call cap0 from _call_cap0
    call cap1 from _call_cap1



    return


label before_start:
    if persistent.game_ended:
        dev "{move}Оу, я смотрю ты запустил игру ещё раз? \nДумаешь здесь есть секретные сцены после первого прохождения?{/move}"
        dev "{move}Увы, но нет. Прости уж, \nно это буджетная визуальная новелла от ленивого разработчика. \nЗдесь нет секретов.{/move}"
        dev "{move}Спасибо, что прошёл игру. \nНе знал, куда это вставить, но просто спасибо.\n Для мелкого разработчика вроде меня это большое достижение!{/move}"
    else:
        dev "{move}Добро пожаловать!\n Спасибо, что скачали мою новеллу.{/move}"
        dev "{move}Если вы играли в мои прошлые новеллы,\n то надеюсь вам понравится и эта.{/move}"
        dev "{move}Если же это ваш первый проект,\n можете оценить и остальные.{/move}"
        dev "{move}Простите, что отвлёк.\n Наслаждайтесь историей и помните, что все события\n вымышленны и всем участницам исполнилось 18.{/move}"
    return



label choose_name:
    python:
        if(persistent.lang == "russian"):
            mcname = renpy.input("Введите ваше имя (стандартно: Игрок)").strip()
            if(mcname == ""):
                mcname = "Игрок"
        else:
            mcname = renpy.input("Enter your name (default: Player)").strip()
            if(mcname == ""):
                mcname = "Player"

    if mcname.upper() == "MITA" or mcname.upper() == "МИТА":
        mita "Ну уж нет! Это моё имя! А раз ты смеешь пытаться его украсть, я ураду твоё!"
        python:
            if(persistent.lang == "russian"):
                mcname = os.getlogin()
            else:
                mcname = os.getlogin()
    if mcname.upper() == "ISVRAT" or mcname.upper() == "ИЗВРАТ" or mcname.upper() == "ДИН" or mcname.upper() == "DIN":
        dev "{move}О, интерененько. Отличное имя, но прости, я против. \nДавай лучше попробуем кое-что другое. {/move}"
        python:
            if(persistent.lang == "russian"):
                mcname = os.getlogin()
            else:
                mcname = os.getlogin()



    return




label ask_about_18:
    if persistent.first_start:
        dev "All of the events that take place in this game are fiction.\nAll coincidences with reality are coincidences."
        dev "All characters are 18 years of age or older.\nThe character referred to as 'sister' is a step sister and is not directly related to any of the characters."
        menu:
            "This game contains erotic content with elements of violence and profanity. You must be at least 18 years old to play."
            "I am over 18 years old":

                $ persistent.first_start = False
            "I am under 18 years old":
                $ renpy.quit()
    return


default persistent.first = True

init python:
    if persistent.first is None:
        persistent.first = True

label splashscreen:
    if persistent.first:
        scene black with dissolve

        dev "All of the events that take place in this game are fiction.\nAll coincidences with reality are coincidences.\nAll characters are 18 years of age or older."
        menu:
            "This game contains erotic porn content with elements of violence and profanity. You must be at least 18 years old to play."
            "I am over 18 years old":

                $ persistent.first = False
            "I am under 18 years old":
                $ renpy.quit()
    return



label version_end:
    stop music fadeout 1
    scene black
    dev "{move}На этом завершается версия [config.version]!\n Надеюсь она вам понравилась!{/move}"
    dev "{move}Если вы играли в публичную версию игры, \nто вероятно, следующая версия уже доступна!{/move}"
    dev "{move}Следующую версию можно найти на моём {/move}{a=https://www.patreon.com/isvrat}Патреоне{/a}{move}!!{/move}"
    dev "{move}На патреоне находится куча дополнительной информации и\n важные опросы, влияющие на будущее игры.{/move}"
    dev "{move}Ещё раз спасибо за игру. \nНадеюсь, ещё увидимся!{/move}"
    $ MainMenu(confirm=False)()
    return



default persistent.warn_sperm_eating = False

default persistent.warn_pegging = False
default persistent.warn_femboy = False
default persistent.warn_gay = False

default persistent.warn_hardcore = False
default persistent.warn_guro = False

default persistent.warn_urination = False
default persistent.warn_scat = False

define patreon_version = True
default persistent.patreon_mode = False

init 1:
    if not patreon_version:
        $ persistent.patreon_mode = False


default persistent.drank_saliva = False



init 5 python:
    def images_auto(folders=[ "images","cap0", "mary_kuki", "saki", "requested", "prolog", "mary_saki", "mary_alex", "mary", "alex", "cap1", "cap0", "cap2" ], spaces=[ ' ', '_', '/' ], minimum=1):
        config.automatic_images_strip = folders
        config.automatic_images = spaces
        config.automatic_images_minimum_components = minimum
    images_auto(spaces=[ ' ', '/' ])




image cap1_anim4 = Movie(play="images/cap1_anim4.webm", loop = False)
image cap1_anim8 = Movie(play="images/cap1_anim8.webm", loop = False)
# Decompiled by unrpyc: https://github.com/CensoredUsername/unrpyc
