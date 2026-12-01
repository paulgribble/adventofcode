
with open("input") as fid:
	IDs = [line.strip() for line in fid.readlines()]

ID_dict = {}
for id in IDs:
	if id not in ID_dict.keys():
		ID_dict[id] = 0
	else:
		ID_dict[id] += 1

max3 = sorted(ID_dict.values())[-3:]

top3 = set()
for mv in max3:
	mlist = [k for k,v in ID_dict.items() if v == mv]
	for m in mlist:
		if (len(top3) < 3):
			top3.add(int(m))
top3 = list(top3)

a = 1;
for t in top3:
	a = a * t

print(f"part 1: {a}")

min3 = sorted(ID_dict.values())[1:4]

top3 = set()
for mv in min3:
	mlist = [k for k,v in ID_dict.items() if v == mv]
	for m in mlist:
		if (len(top3) < 3):
			top3.add(int(m))
top3 = list(top3)

a = 1;
for t in top3:
	a = a * t

print(f"part 2: {a}")
