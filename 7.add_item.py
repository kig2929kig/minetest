import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()

# 아이템을 넣을 플레이어입니다. minetest.conf의 name = MineyPlayer 와 같은 이름이고,
# 다른 이름으로 접속했다면 이 줄만 바꾸면 됩니다. (예: mt.player["내이름"], mt.player[0])
player = mt.player.MineyPlayer

# 인벤토리에 아이템 넣기 : player.inventory.add(아이템, 개수)
# 아이템 이름은 mt.node.type(블록)이나 mt.tool(도구)에서 가져올 수 있습니다.
player.inventory.add(mt.node.type.default.dirt, 99)      # 흙 99개
player.inventory.add(mt.tool.default.pick_diamond, 1)    # 다이아몬드 곡괭이 1개

# 인벤토리에서 아이템 빼기 : player.inventory.remove(아이템, 개수)
player.inventory.remove(mt.node.type.default.dirt, 9)    # 흙 9개

# 게임에서 I 키를 누르면 인벤토리를 볼 수 있습니다.
print("인벤토리에 아이템을 넣었습니다.")
