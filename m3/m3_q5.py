# 次のプログラムが実行されたとき、print関数によって出力される値を、解答群の中から選べ。
list_date = [1,9,9,1,2,7]

print(max(list_date) >= min(list_date * 5))	# ...(25)エ:True

month = ''
day = ''
for i in list_date[4:5]:
	month += str(i)
for i in list_date[-1:]:
	day += str(i)
print(f'{month:0>2}月 {day:0>2}日')	# ...(26)ア:02月07日

list_a = []
for i in list_date:
	list_a.append(-i)
print(list_a)	# ...(27)ア:[-1,-9,-9,-1,-2,-7]

list_b = []
list_c = list_date[::-1]
index = 0
while index < len(list_date):
	list_b.append(list_date[index] + list_c[index])
	index += 1
print(list_b)	# ...(28)エ:[8,11,10,10,11,8]

total = sum(list_date)
if total != 11 and total != 22 and total != 33 and total != 44:
	while total >9:
		new_total =0
		for i in str(total):
			new_total += int(i)
		total = new_total
print(total)	# ...(29)ア:2

