import miney

mt = miney.Minetest()

# 낮으로 만듭니다. (0.0 자정, 0.5 정오)
mt.time_of_day = 0.5

# 플레이어의 현재 좌표를 읽습니다.
# MineyPlayer는 minetest.conf의 name 값입니다. 다른 이름으로 접속했다면 mt.player["이름"] 또는 mt.player[0]으로 바꾸세요.
pos = mt.player.MineyPlayer.position

print(pos['x'])  # 동(+) / 서(-)
print(pos['y'])  # 위(+) / 아래(-)
print(pos['z'])  # 남(+) / 북(-)


# 좌표를 바꿔서 플레이어를 옮깁니다.
# x를 1 줄이면 플레이어가 서쪽으로 1칸 이동합니다.
mt.player.MineyPlayer.position = {"x": pos['x'] - 1, "y": pos['y'], "z": pos['z']}

# 참고) x, y, z를 모두 100씩 더하면 하늘 높이로 이동합니다.
# mt.player.MineyPlayer.position = {"x": pos['x'] + 100, "y": pos['y'] + 100, "z": pos['z'] + 100}
