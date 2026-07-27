temperature = int(input("What is the temperature today in Celsius? "))

if temperature < 20:
    activity = "indoor reading"
    print("It is cool today.")
    print("Do", activity)

else:
    activity = "outdoor play"
    print("It is warm today.")
    print("Do", activity)

is_raining = input("Is it raining today? (yes/no): ")
if is_raining == "yes":
    print("Choose an indoor activity or carry an umbrella!")


homework_time = int(input("How many minutes will you spend on homework today? "))
if homework_time > 60:

    needs_break = "yes"
    print("Homework will take a long time today.")
    print("Take a short break before your", activity)

else:
    needs_break = "no"
    print("Homework is easy and short today.")
    print("No long break needed before your", activity)

has_free_time = input("Do you have free time today? (yes/no): ")
if has_free_time == "yes":
    final_task = "hobby time"
    print("Fortunately you have free time today.")
    print("Enjoy your", final_task)

else:
    final_task = "plan time"
    print("Unfortunately you don't have much free time today.")
    print("Use some time for", final_task)


print("")
print("-----!!DAILY ACTIVITY PLANNER!!------")
print("Temperature:", temperature)
print("Activity Chosen:", activity)
print("Raining:", is_raining)
print("Study Break Needed:", needs_break)
print("Final Task:", final_task)
print("-*-*-*-*-*-*-*-_-*-*-*-*-*-*-*-*-*-*")