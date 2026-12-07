import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()

# 플레이어의 중력(gravity)을 바꿉니다.
# 기본값은 1이고, 0.5는 중력이 절반(달에서 걷는 느낌), 0은 중력이 없어 둥둥 떠다닙니다.
mt.player.MineyPlayer.gravity = 0.3

# 지금 적용된 중력 값을 확인합니다.
print(mt.player.MineyPlayer.gravity)
