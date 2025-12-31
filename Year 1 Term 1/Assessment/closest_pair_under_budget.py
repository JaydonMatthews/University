def closest_pair_under_budget(prices, budget):

    pair_prices = []

    item_pairs = []

    new_prices = []

    new_items = []

    highest_price = []

    highest_items = ""

    split = ""

    split_list = []

    for i in range(len(prices)):
        for item in range(i + 1, len(prices)):
            price = prices[i][1] + prices[item][1]
            items =  prices[i][0] + "," + prices[item][0]
            pair_prices.append(price)
            item_pairs.append(items)

    for price, item in zip(pair_prices, item_pairs):
        if price <= budget:
            new_prices.append(price)
            new_items.append(item)

    if len(new_prices) == 0:
        return None

    highest_price.append(max(new_prices))
    index_of_max = new_prices.index(max(new_prices))

    highest_items += new_items[index_of_max]

    # A loop for going through all the characters in the string
    for char in highest_items:
        # Once the character is the seperator the word is saved to the list
        if char == ",":
            # Adds the word to the list
            split_list.append(split)
            # Resets the empty string for more words
            split = ""

        # Adds the characters to the empty string
        else:
            split += char
    
    # Adds the word to the list
    split_list.append(split)

    return split_list
    
closest_pair_under_budget = closest_pair_under_budget([("tv", 300), ("mobile phone", 800), ("laptop", 600), ("pc", 500), ("mouse", 700)], 1000)

print(closest_pair_under_budget)