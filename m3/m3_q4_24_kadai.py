'''
m3_q4_24.pyを参考に、出力例の結果になるように変数a、bの値を変更してください。
条件式を確認し、どの分岐が実行されるか考えましょう。

【出力例】
<class 'int'> <class 'str'>
'''

a = -5
b = -10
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

print(f'{type(c)}{type(d)}')
print(c)
