import miney

mt = miney.Minetest()

# fly 권한을 줍니다. 게임에서 K 키를 누르면 비행 모드가 켜지고 꺼집니다.
# 스페이스바를 누르면 상승하고, Shift 키를 누르면 하강합니다.
mt.player.MineyPlayer.fly = True

# 이동 속도도 함께 바꿉니다. (기본값 1)
mt.player.MineyPlayer.speed = 5

# 참고: mt.player.MineyPlayer.fly = 5 처럼 숫자를 넣으면 속도까지 한 번에 바뀝니다.
