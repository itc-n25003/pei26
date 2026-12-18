'''
1から21までの奇数の合計を求めるPythonプログラムを作成してください。
やり方は問いません、自由に作成してみてください。
'''
odd_number = []
for i in range(1,22):
	if i % 2 == 1:
		odd_number.append(i)

result = sum(odd_number)
print(result)
