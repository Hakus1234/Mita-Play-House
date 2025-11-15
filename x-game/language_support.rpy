default persistent.lang = "english"

init -2 python:
    LANGUAGE_CHOICES = [
        ("english", _("English")),
        ("brasileiro", _("Português (BR)")),
        ("russian", _("Русский")),
    ]

    def language_action(lang_code):
        """
        Returns an action list that switches the in-game language while keeping persistent state in sync.
        """
        available = set(renpy.known_languages())
        target = lang_code if lang_code in available else None
        return [Language(target), SetField(persistent, "lang", lang_code)]
