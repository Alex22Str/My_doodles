# Initialize starting variable
# total_muffins = 543
# containers_sold = 160

# Prompting starting variables
total_muffins = int(input('\tHow many Muffins were baked? = ',))
if total_muffins <= 0:
    print("There is nothing to count, isn't it?")
    raise SystemExit
containers_sold = int(input('How many Containers of 3 pcs were sold? = ',))
if containers_sold < 0:
    print("You can't be serious, right?")
    raise SystemExit

# Wrong counting
if total_muffins - containers_sold * 3 < 0:
    print("Oops, looks like you have sold more muffins than you baked, check it again!")
    raise SystemExit

# Calculate and print how many muffins were sold at full price
full_price_muffins = containers_sold * 3
print(f'Muffins sold at full price 5$: {full_price_muffins} pcs')

# Calculate and print how many bags of 5 were made and sold to the kids
bags_for_kids = (total_muffins - full_price_muffins) // 5
print(f'Bags of 5 muffins sold at a discounted rate of $2 per bag for kids: '
      f'{bags_for_kids} bags with {bags_for_kids * 5} muffins total')

# Calculate and print how many muffins were left for the squirrels
muffins_for_squirrels = total_muffins - (full_price_muffins + bags_for_kids * 5)
print(f'Muffins left for neighborhood squirrels: {muffins_for_squirrels} pcs')

# Calculate and print how much total money was earned
money_earned = containers_sold * 5 + bags_for_kids * 2
print(f'Total money earned: {money_earned} $')

# Job evaluation
if total_muffins == 3 * containers_sold:
    print("\tCongratulations!!!\nYou have sold all the Muffins at full price!")
if total_muffins != 3 * containers_sold:
    print("Well Done!")
