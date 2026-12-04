## 次のプログラムに対する設問の答えとして適切なものを、解答群の中から選べ。
# 次のプログラムを実行した結果として、正しいものはどれか。
colors = '赤:青:黃'
parts = colors.split(':')
number = len(colors)
print(parts[1]+number * parts[2])	# ...(18)エ:「青黃黃黃黃黃」が表示される

# 次のプログラムを実行した結果として、正しいものはどれか。
list_a = []
for x in range(1,10):
	if x % 2 ==1:
		continue
	list_a.append(x)
print(list_a)	# ...(19)「[2,4,6,8]」が表示される。

# 次のプログラムを実行した結果として、正しいものはどれか。
def check_num(num):
	a = num[1]
	b = num[-1]
	c = len(num) == 919
	d = len(num) > 0
	
	if a == b and c and d:
		print(a * b)
	elif a== b or c or d:
		print(b * 2)

num = '919'
check_num(num)	# ...(20)エ:「99」が表示される。

# 次のプログラムを実行した結果として、正しいものはどれか。
a = 0b101100
b = 0b110110
c = []
c.append(bin(a & b).count('1'))
c.append(bin(a | b).count('1'))
c.append(bin(a ^ b).count('1'))
c.append(bin(a >> 2).count('1'))
print(c) # ...(21)イ:「[2,4,3,3]」が表示される

# 次のプログラムを実行した結果として、正しいものはどれか。
a = [1,2,3]
b = [1,2,3]
c = a + b

if a is b:
	print(1)
elif a + b is c:
	print(2)
elif a == b :
	print(3)
elif a +b == c:
	print(4)
#(22)ウ:「3」が表示される。

# 次のプログラムを実行した結果として、正しいものはどれか。
a = 10
b = 1
x = []

while b <= 3:
	y = divmod(a, b)
	y = list(y)
	x += y
	b +=1
x = tuple(x)
print(x)	# ...(23)ア:「(10,0,5,0,3,1)が表示される」

# 次のプログラムを実行した結果として、正しいものはどれか。
a = -100
b = 10
if a < 0 and b < 0 and a > b:
	c = a + b
	d = '有効な数字ではありません'
elif (a < 0 and b <0) or a > b:
	c = a / b
	d = '有効な数字ではありません'
elif (a < 0 or b < 0) and a > b:
	c = a + b
	d = a > b
else:
	c = a / b
	d = a > b

print(f'{type(c)}{type(d)}')	# ... (24)ア:「<class 'float'> <class 'bool'>が表示される。
