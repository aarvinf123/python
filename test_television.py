from television import Television


def test_power():
    tv = Television()
    tv.power()
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"


def test_volume_up():
    tv = Television()
    tv.power()
    tv.volume_up()
    assert str(tv) == "Power = True, Channel = 0, Volume = 1"


def test_channel_wrap():
    tv = Television()
    tv.power()
    for _ in range(4):
        tv.channel_up()
    assert str(tv) == "Power = True, Channel = 0, Volume = 0"
