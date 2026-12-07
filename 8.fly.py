import miney

mt = miney.Minetest()

# MineyPlayer는 minetest.conf의 name 값입니다. 다른 이름으로 접속했다면 mt.player["이름"] 또는 mt.player[0]으로 바꾸세요.

# fly 권한을 줍니다. 게임에서 K 키를 누르면 비행 모드가 켜지고 꺼집니다.
# 스페이스바를 누르면 상승하고, Shift 키를 누르면 하강합니다.
mt.player.MineyPlayer.fly = True

# 이동 속도도 함께 바꿉니다. (기본값 1)
mt.player.MineyPlayer.speed = 5

# 참고: mt.player.MineyPlayer.fly = 5 처럼 숫자를 넣으면 속도까지 한 번에 바뀝니다.
