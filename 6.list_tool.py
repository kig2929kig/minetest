import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()


# 사용 가능한 도구(tool) 목록을 출력합니다.
for item in mt.tool:
    print(item)
