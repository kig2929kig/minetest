import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()


# 접속한 모든 플레이어 목록을 출력합니다.
print(list(mt.player))
