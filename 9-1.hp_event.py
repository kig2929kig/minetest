import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()

# MineyPlayer는 minetest.conf의 name 값입니다. 다른 이름으로 접속했다면 mt.player["이름"] 또는 mt.player[0]으로 바꾸세요.
player = mt.player.MineyPlayer

# 체력(hp) 바꾸기
# 하트 1개가 2이고, 0 ~ 20 사이의 정수만 넣을 수 있습니다. 0으로 만들면 죽습니다.
player.hp = 10

# 지금 체력을 확인합니다. (하트 5개)
print("현재 체력:", player.hp)


# 참고) 체력 변화 이벤트
# mineysocket 모드에는 체력이 바뀔 때 알려 주는 player_hpchanged 이벤트가 있습니다.
# 이벤트를 받는 기능은 miney와 mineysocket 버전에 따라 동작이 다르기 때문에 주석으로 남겨 둡니다.
# (이 저장소의 예제는 miney 0.2.x 기준이고, 배포판에 들어 있는 mineysocket에는 이벤트 기능이 없습니다.)
#
# # 체력이 바뀔 때 실행되는 함수(콜백) : 플레이어 이름, 바뀐 체력 양, 이유 순서로 받습니다.
# def print_hp_change(player_name, hp_change, reason):
#     print("체력 변화:", player_name, hp_change, reason)
#
# # 이벤트 등록
# mt.on_event("player_hpchanged", print_hp_change)
