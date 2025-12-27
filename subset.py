
nums = list(map(int, input().split()))

subset = [0]

for i in nums:
    new= []
    for s in subset:
        new.append(s + i)
    subset.extend(new)


print(subset)
