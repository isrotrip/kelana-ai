def print_trip_summary(
  destination,
  days,
  budget,
  travel_style,
  hotel_cost,
  food_cost,
  transportation_cost,
  miscellanous_cost
):
  total_estimated_cost = (
    hotel_cost
    + food_cost
    + transportation_cost
    + miscellanous_cost
  )

  print("-----------------")
  print("KelanaAI")
  print("-----------------")
  print(f"Destination : {destination}")
  print(f"Days        : {days}")
  print(f"Budget      : {budget}")
  print(f"Travel Style: {travel_style}")
  print(f"Hotel Cost  : {hotel_cost}")
  print(f"Food Cost   : {food_cost}")
  print(f"Transport   : {transportation_cost}")
  print(f"Misc Cost   : {miscellanous_cost}")
  print(f"Total Cost  : {total_estimated_cost}")

  if total_estimated_cost > budget:
    print("Budget exceeded.")

  print()

print_trip_summary("Japan", 5, 1500, "Family", 900, 300, 250, 100)
print_trip_summary("Bali", 3, 800, "Backpacker", 300, 150, 100, 75)
