# 次のプログラムの説明およびプログラムを読んで、プログラム中の[]に入れる適切な語句を、解答群の中から選べ

def fukuri(ganpon, nenri, nensu):
	zandaka = ganpon * 10000
	for i in range(nensu):
		zandaka []	# ...(30)ウ: += zandaka * nenri
	return int(zandaka)

def tanri(ganpon,nenri,nensu):
	zandaka = ganpon * 10000
	for i in range(nensu):
		zandaka += []	# ...(31)ア: ganpon * 10000 * nenri
    return int(zandaka)

def hikaku(ganpon,nenri,nensu):
	print(f'元本{ganpon}万円、年利{nenri:.0%}で{nensu}年間預けた場合')
	fu = fukuri(ganpon, nenri, nensu) / 10000
	ta = tanri(ganpon, nenri, nensu) / 10000
	print(f'福利のほうが{[]}万円多く受け取ることができます')	# ...(32)イ:fu -ta: .1f

def hitsuyou_nensu(ganpon, nenri, uketori):
	print(f'年利{nenri:.0%}で利子を{uketori}万円受け取るには')
	kaku_f = 0
	year_f = 0
	while kaku_f < []:	# ...(33)イ:uketori * 10000
		kaku_f = hukuri(ganpon, nenri, year_f ) - ganpon * 10000
		year_f += 1
	kaku_t
	year_t
	while kaku_t < []:	# ...(33)イ:uketori * 10000
		kaku_t = tanri(ganpon, nenri, []) - ganpon * 10000	# ...(34)エ:year_t + 1
		year_t += 1
	print(f'複利で{year_f}年、単利で{year_t}年かかります。')

hikaku(100, 0.05, 10)
hitsuyou_nensu(100, 0.05, 300)
