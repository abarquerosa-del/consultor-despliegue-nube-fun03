from motor_validacion import modo_verificacion


def base_falsa() -> dict:
    return {
        "p": False,
        "q": False,
        "r": False,
        "s": False,
        "t": False,
        "u": False,
        "v": False,
        "w": False,
    }


def test_iaas_valido() -> None:
    cfg = base_falsa()
    cfg["q"] = True
    valida, compatibles, incumplimientos = modo_verificacion(cfg)
    assert valida is True
    assert "E1 (IaaS)" in compatibles
    assert len(incumplimientos) == 0


def test_saas_valido() -> None:
    cfg = base_falsa()
    cfg["p"] = True
    cfg["r"] = True
    valida, compatibles, incumplimientos = modo_verificacion(cfg)
    assert valida is True
    assert "E3 (SaaS)" in compatibles
    assert len(incumplimientos) == 0


def test_restriccion_so_simultaneo_invalido() -> None:
    cfg = base_falsa()
    cfg["p"] = True
    cfg["q"] = True
    valida, _, incumplimientos = modo_verificacion(cfg)
    assert valida is False
    assert any("R1" in msg for msg in incumplimientos)


if __name__ == "__main__":
    test_iaas_valido()
    test_saas_valido()
    test_restriccion_so_simultaneo_invalido()
    print("Todas las pruebas pasaron correctamente.")