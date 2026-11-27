kana_list = [
    ["あ", "い", "う", "え", "お"],
    ["か", "き", "く", "け", "こ"],
    ["さ", "し", "す", "せ", "そ"],
    ["た", "ち", "つ", "て", "と"],
    ["な", "に", "ぬ", "ね", "の"],
    ["は", "ひ", "ふ", "へ", "ほ"],
    ["ま", "み", "む", "め", "も"],
    ["や", "゛", "ゆ", "゜", "よ"],
    ["ら", "り", "る", "れ", "ろ"],
    ["わ", "っ", "を", "ー", "ん"],
]


def search_kana_idx(kana):
    hirabun = list(kana)
    codes = ""
    for i in hirabun:
        for B_idx, B in enumerate(kana_list):
            for S_idx, S in enumerate(B):
                if 9 < B_idx or 4 < S_idx:
                    codes += "?"
                elif S == i:
                    codes += str(B_idx) + str(S_idx)
    return codes


def decryption(a):
    line = ""
    split_a = [a[i : i + 2] for i in range(0, len(a), 2)]
    if len(a) % 2 == 0:
        for i in split_a:
            r = list(map(int, list(i)))
            if r[0] <= 9 and r[1] <= 4:
                line += kana_list[r[0]][r[1]]
            else:
                line += "?"
    else:
        line = "暗号の文字数は偶数でなければいけません"
    return line


hirabun = input("ひらがなの文を入力してください：")
ango = input("暗号を入力してください：")
ango_result = search_kana_idx(hirabun)
hukugo_result = decryption(ango)
print(f"暗号化の結果は{ango_result}で、複合の結果は{hukugo_result}です")
