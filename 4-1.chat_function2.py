import miney

# 실행 중인 Minetest와 miney 연결
# miney는 Minetest에서 파이썬 프로그래밍을 하기 위한 API입니다.
mt = miney.Minetest()


# 채팅 기능
def start_chat():
    # 채팅에 붙일 이름입니다. minetest.conf의 name = MineyPlayer 와 같은 이름이고,
    # 다른 이름으로 접속했다면 이 줄만 바꾸면 됩니다.
    player = "MineyPlayer"

    while True:
        msg = input("채팅(종료: q or Q) => ")
        if msg in ['q', 'Q']:
            break
        mt.chat.send_to_all(player + ": " + msg)


# 메뉴
def menu():
    print("****************")
    print("* 1 : 채팅     *")
    print("* 0 : 종료     *")
    print("****************")

    menu_number = input("메뉴 선택 : ")
    # 숫자가 아닌 값을 입력해도 프로그램이 멈추지 않도록 처리합니다.
    try:
        return int(menu_number)
    except ValueError:
        return -1


while True:
    select = menu()
    if select == 1:
        start_chat()
    elif select == 0:
        print("종료합니다.")
        break
    else:
        print("1 또는 0을 입력하세요.")
