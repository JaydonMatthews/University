prices = [2, 67, 12, 9, 32]

print(min(prices))
print(max(prices))

total = prices[0] + prices[-1]
print(f"Total: {total}")

prices.append(total)
print("Updated list:", prices)

prices.sort()
print("Ascending:", prices)

prices.sort(reverse = True)
print("Descending:", prices)

avg = sum(prices) / len(prices)
print("Average:", avg)