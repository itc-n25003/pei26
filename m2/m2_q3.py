# 次のプログラムを実行したとき、print関数によって出力される値エオ、解答群の中から選べ。

list_a = [7.0, 9.0, 11, 14.0, 3, 4.0, 2]
list_b = [12, 1, 6.0, 3, 7]

print(list_a[1] * list_b[-2])  # ...(12) エ:27.0 ※ 9.0 * 3
print(str(list_a[4] + int(list_b[2])) + "番")  # ...(13)イ:9番   ※ 3 + 6
print(divmod(list_a[3], list_b[4]))  # ...(14)エ:(2.0 ,0)   ※ 14.0 / 7

list_c = [2.05, 5]
list_b += list_c

print(list_a[2] % list_b[4])  # ...(15)ウ:4   ※ 11 % 7
print(min(list_b[2:6]))  # ...(16)イ:2.05   ※ [6.0,3,7,2.05]
print(round(list_c[0], list_b[1]))  # ...(17)ア:2.0 ※ round(2.05,1)
