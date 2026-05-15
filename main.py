import auth, counter, shop

auth.login("Alisher")
auth.login("Sevara")
shop.buy("Alisher", "book")
shop.buy("Sevara", "phone")
shop.buy("Alisher", "pen")
number_tot = counter.get_count()
print(f"Total visits: {number_tot}")