def get_age_group(age):
    """
    Retorna a faixa etária com base na idade em anos dentro do intervalo 0..150
    caso contrário, retorna 'desconhecido'.
    """
    if 0 <= age <= 14:
        return 'crianças'
    if 15 <= age <= 24:
        return 'jovens'
    if 25 <= age <= 64:
        return 'adultos'
    if 65 <= age < 150:
        return 'idosos'
    return 'desconhecido'


def test_get_age_group():
    """teste de unidade para get_age_group"""
    assert get_age_group(-1) == 'desconhecido'
    assert get_age_group(0) == 'crianças'
    assert get_age_group(14) == 'crianças'
    assert get_age_group(15) == 'jovens'
    assert get_age_group(24) == 'jovens'
    assert get_age_group(25) == 'adultos'
    assert get_age_group(64) == 'adultos'
    assert get_age_group(65) == 'idosos'
    assert get_age_group(80) == 'idosos'
    assert get_age_group(150) == 'desconhecido'
    
