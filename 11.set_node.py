import miney

mt = miney.Minetest()

# 플레이어의 현재 좌표를 읽습니다.
# MineyPlayer는 minetest.conf의 name 값입니다. 다른 이름으로 접속했다면 mt.player["이름"] 또는 mt.player[0]으로 바꾸세요.
pos = mt.player.MineyPlayer.position
print(pos)

# 플레이어 앞(x 방향)으로 1칸 옮겨서, 그 자리에 흙 블록 5개를 놓습니다.
pos['x'] += 1

for i in range(5):
    mt.node.set(pos, "default:dirt")
    pos['x'] += 1

# 블록을 놓은 자리를 볼 수 있도록 플레이어를 옮깁니다.
mt.player.MineyPlayer.position = {"x": pos['x'] - 1, "y": pos['y'], "z": pos['z'] + 1}
