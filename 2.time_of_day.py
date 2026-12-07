import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()


# Minetest 게임 안의 현재 시간을 나타냅니다.
# 0.0 ~ 1.0 사이의 값이고, 0.0은 자정(00:00), 0.5는 정오(12:00), 1.0은 다음 날 자정입니다.
mt.time_of_day = 0.5

# 바뀐 시간을 확인합니다.
print(mt.time_of_day)
