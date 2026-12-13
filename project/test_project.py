from project import normalizar, limpar_nome, achar_album, albuns 

def test_normalizar():
    assert normalizar("BEYONCE") == ("beyonce")
    assert normalizar("beyoncé") == ("beyonce")
    assert normalizar("Beyonce") == ("beyonce")
    assert normalizar("   beyonce   ") == ("beyonce")


def test_limpar_nome():
    assert limpar_nome("thriller") == "thriller"
    assert limpar_nome("ultraviolence (deluxe)") == "ultraviolence"
    assert limpar_nome("ultraviolence [deluxe]") == "ultraviolence"
    assert limpar_nome("dance in the flames - single") == "dance in the flames"
    assert limpar_nome("algo - EP") == "algo"
    assert limpar_nome("algo - SINGLE") == "algo"
    assert limpar_nome("Shakira (feat. Marty) - Single") == "Shakira"
    assert limpar_nome("Abbey Road (Remastered) (Deluxe)") == "Abbey Road"
    assert limpar_nome("(thriller)") == "(thriller)"
    assert limpar_nome("  Thriller  ") == "Thriller"


def test_achar_album():

    primeiro = albuns[0]
    ultimo = albuns[-1]

    assert achar_album(primeiro["id"]) == primeiro
    assert achar_album(ultimo["id"]) == ultimo
    assert achar_album(-1) is None
    assert achar_album(0) is None
    assert achar_album(None) is None