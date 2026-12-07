import miney

mt = miney.Minetest()

# 플레이어의 이동 속도를 바꿉니다. (기본값 1)
# MineyPlayer는 minetest.conf의 name 값입니다. 다른 이름으로 접속했다면 mt.player["이름"] 또는 mt.player[0]으로 바꾸세요.
mt.player.MineyPlayer.speed = 5
