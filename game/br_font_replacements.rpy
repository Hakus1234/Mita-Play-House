init -1 python:
    # Ensure the Brazilian translation always uses a font with full Latin support.
    _br_font_map = {
        "fonts/a_AvanteInt_Book.ttf": "fonts/DejaVuSans.ttf",
        "fonts/Gecko.ttf": "fonts/DejaVuSans.ttf",
    }

    font_map = config.font_replacement_map.setdefault("brasileiro", {})
    font_map.update(_br_font_map)

