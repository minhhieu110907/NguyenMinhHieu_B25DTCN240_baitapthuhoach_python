import json
import os

FILE_NAME = "data.json"


def load_players():

    if not os.path.exists(FILE_NAME):
        return []

    try:

        with open(
            FILE_NAME,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    except:
        return []


def save_players(player_list):

    with open(
        FILE_NAME,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            player_list,
            file,
            ensure_ascii=False,
            indent=4
        )


def duplicate_id(
    player_list,
    player_id
):

    return next(
        (
            player
            for player in player_list
            if player["ma_ct"] == player_id
        ),
        None
    )


def calculate_score(
    ban_thang,
    kien_tao
):

    return (
        ban_thang * 2
    ) + kien_tao


def evaluate_title(score):

    if score > 40:
        return "Vàng"

    elif score > 20:
        return "Bạc"

    return "Đồng"


def player_id_process(
    player_list
):

    while True:

        player_id = input(
            "Nhập mã cầu thủ: "
        ).strip().upper()

        if player_id == "":
            print(
                "Mã cầu thủ không được để trống!"
            )
            continue

        player = duplicate_id(
            player_list,
            player_id
        )

        if player:
            print(
                "Mã cầu thủ đã tồn tại!"
            )
            continue

        return player_id


def player_name_process():

    while True:

        player_name = input(
            "Nhập tên cầu thủ: "
        ).strip().title()

        if player_name == "":
            print(
                "Tên cầu thủ không được để trống!"
            )
            continue

        return player_name


def input_number(title):

    while True:

        try:

            raw = input(
                f"Nhập {title}: "
            ).strip()

            if raw == "":
                print(
                    "Không được để trống!"
                )
                continue

            value = int(raw)

            if value < 0:
                print(
                    "Giá trị phải >= 0!"
                )
                continue

            return value

        except ValueError:

            print(
                "Phải nhập số nguyên!"
            )


def display_players(
    player_list
):

    if len(player_list) == 0:

        print(
            "Danh sách cầu thủ trống!"
        )

        return

    print("-" * 120)

    print(
        f"{'STT':<5}"
        f"{'MÃ CT':<10}"
        f"{'TÊN':<25}"
        f"{'SỐ TRẬN':<12}"
        f"{'BÀN THẮNG':<15}"
        f"{'KIẾN TẠO':<15}"
        f"{'ĐIỂM':<10}"
        f"{'DANH HIỆU'}"
    )

    print("-" * 120)

    for index, player in enumerate(
        player_list,
        start=1
    ):

        print(
            f"{index:<5}"
            f"{player['ma_ct']:<10}"
            f"{player['ten_ct']:<25}"
            f"{player['so_tran']:<12}"
            f"{player['ban_thang']:<15}"
            f"{player['kien_tao']:<15}"
            f"{player['diem_thanh_tich']:<10}"
            f"{player['danh_hieu']}"
        )

    print("-" * 120)


def show_players():

    players = load_players()

    display_players(players)


def add_players(
    player_list
):

    player_id = player_id_process(
        player_list
    )

    player_name = (
        player_name_process()
    )

    so_tran = input_number(
        "số trận"
    )

    ban_thang = input_number(
        "bàn thắng"
    )

    kien_tao = input_number(
        "kiến tạo"
    )

    score = calculate_score(
        ban_thang,
        kien_tao
    )

    title = evaluate_title(
        score
    )

    player_list.append(
        {
            "ma_ct": player_id,
            "ten_ct": player_name,
            "so_tran": so_tran,
            "ban_thang": ban_thang,
            "kien_tao": kien_tao,
            "diem_thanh_tich": score,
            "danh_hieu": title
        }
    )

    save_players(
        player_list
    )

    print(
        "Đã thêm cầu thủ thành công!"
    )


def update_players(
    player_list
):

    player_id = input(
        "Nhập mã cầu thủ cần sửa: "
    ).strip().upper()

    player = duplicate_id(
        player_list,
        player_id
    )

    if not player:

        print(
            "Không tìm thấy cầu thủ!"
        )

        return

    player["ban_thang"] = (
        input_number(
            "bàn thắng"
        )
    )

    player["kien_tao"] = (
        input_number(
            "kiến tạo"
        )
    )

    player["diem_thanh_tich"] = (
        calculate_score(
            player["ban_thang"],
            player["kien_tao"]
        )
    )

    player["danh_hieu"] = (
        evaluate_title(
            player["diem_thanh_tich"]
        )
    )

    save_players(
        player_list
    )

    print(
        "Cập nhật thành công!"
    )


def delete_players(
    player_list
):

    player_id = input(
        "Nhập mã cầu thủ cần xóa: "
    ).strip().upper()

    player = duplicate_id(
        player_list,
        player_id
    )

    if not player:

        print(
            "Không tìm thấy cầu thủ!"
        )

        return

    confirm = input(
        "Bạn có chắc muốn xóa? (co/khong): "
    ).strip().lower()

    if confirm == "co":

        player_list.remove(
            player
        )

        save_players(
            player_list
        )

        print(
            "Đã xóa thành công!"
        )

    else:

        print(
            "Đã hủy thao tác!"
        )


def search_players(
    player_list
):

    choice = input("""
1. Tìm theo mã
2. Tìm theo tên

Lựa chọn: """
    ).strip()

    result = []

    if choice == "1":

        player_id = input(
            "Nhập mã cầu thủ: "
        ).strip().upper()

        result = [

            player

            for player in player_list

            if player["ma_ct"]
            == player_id
        ]

    elif choice == "2":

        keyword = input(
            "Nhập tên cầu thủ: "
        ).strip().lower()

        result = [

            player

            for player in player_list

            if keyword
            in player["ten_ct"].lower()
        ]

    else:

        print(
            "Lựa chọn không hợp lệ!"
        )

        return

    display_players(result)


def sort_players(
    player_list
):

    choice = input("""
1. Điểm thành tích giảm dần
2. Bàn thắng giảm dần

Lựa chọn: """
    ).strip()

    if choice == "1":

        player_list.sort(
            key=lambda player:
            player["diem_thanh_tich"],
            reverse=True
        )

    elif choice == "2":

        player_list.sort(
            key=lambda player:
            player["ban_thang"],
            reverse=True
        )

    else:

        print(
            "Lựa chọn không hợp lệ!"
        )

        return

    display_players(
        player_list
    )


def statistics_title(
    player_list
):

    title_list = []

    for player in player_list:

        title_list.append(
            player["danh_hieu"]
        )

    print(
        "\n===== THỐNG KÊ DANH HIỆU ====="
    )

    for title in [
        "Vàng",
        "Bạc",
        "Đồng"
    ]:

        print(
            f"{title}: "
            f"{title_list.count(title)}"
        )


def top_bottom_players(
    player_list
):

    if len(player_list) == 0:

        print(
            "Danh sách cầu thủ trống!"
        )

        return

    max_score = max(
        player["diem_thanh_tich"]
        for player in player_list
    )

    min_score = min(
        player["diem_thanh_tich"]
        for player in player_list
    )

    highest_players = [

        player

        for player in player_list

        if player["diem_thanh_tich"]
        == max_score
    ]

    lowest_players = [

        player

        for player in player_list

        if player["diem_thanh_tich"]
        == min_score
    ]

    print(
        "\n===== NHIỀU DANH HIỆU NHẤT ====="
    )

    display_players(
        highest_players
    )

    print(
        "\n===== ÍT DANH HIỆU NHẤT ====="
    )

    display_players(
        lowest_players
    )


def main():

    players = load_players()

    while True:

        choice = input("""
==========================
QUẢN LÝ CẦU THỦ
==========================

1. Hiển thị danh sách cầu thủ
2. Thêm mới cầu thủ
3. Cập nhật cầu thủ
4. Xóa cầu thủ
5. Tìm kiếm cầu thủ
6. Sắp xếp danh sách
7. Thống kê danh hiệu
8. Cầu thủ cao nhất / thấp nhất
9. Thoát

Lựa chọn: """
        ).strip()

        if not choice.isdigit():

            print(
                "Lựa chọn phải là số!"
            )

            continue

        choice = int(choice)

        if choice == 1:
            show_players()

        elif choice == 2:
            add_players(players)

        elif choice == 3:
            update_players(players)

        elif choice == 4:
            delete_players(players)

        elif choice == 5:
            search_players(players)

        elif choice == 6:
            sort_players(players)

        elif choice == 7:
            statistics_title(players)

        elif choice == 8:
            top_bottom_players(players)

        elif choice == 9:

            print(
                "Thoát chương trình!"
            )

            break

        else:

            print(
                "Lựa chọn không hợp lệ!"
            )


if __name__ == "__main__":
    main()