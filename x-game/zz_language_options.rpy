# Arquivo gerado automaticamente pelo Gerador de Tradução Ren'Py - v8.0

screen language():
    tag menu
    
    frame:
        xalign 0.5
        yalign 0.5
        
        vbox:
            xalign 0.5
            spacing 15
            
            label _("Language")
            
            null height 10
            
            hbox:
                xalign 0.5
                spacing 15

                for code, label_text in LANGUAGE_CHOICES:
                    textbutton label_text:
                        style_prefix "check"
                        selected persistent.lang == code
                        action language_action(code)
            
            null height 20
            
            textbutton _("Return") action Return()


# ========================================================================
# TELA DE SELECAO DE IDIOMAS - v8.0
# ========================================================================
#
# Esta tela permite que o jogador selecione o idioma do jogo
#
# COMO ACESSAR:
#    - Atraves do menu Options > Language
#    - Ou atraves do botao "Language" no menu de navegacao
#
# IDIOMAS DISPONIVEIS:
#    - English (padrao)
#    - Todos os idiomas detectados em game/tl/
#
# FUNCIONALIDADES:
#    - Botoes com bandeiras ou nomes dos idiomas
#    - Troca instantanea de idioma
#    - Botao Return para voltar ao menu anterior
#
# ========================================================================
