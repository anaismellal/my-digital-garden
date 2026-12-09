# =========================================
# Student Grade Calculator
# =========================================
def calculate_average(grades):
    total = sum(grades)
    return total / len(grades)

def check_result(student_name, grades):
    avg = calculate_average(grades)
    status = "Passed" if avg >= 10 else "Failed"
    print(f"Student: {student_name} | Average: {avg:.2f}/20 | Status: {status}")


# ==========================================
#   City Weather & Temperature Analyzer
# ==========================================

weather = [("Cairo", 32), ("London", 18), ("Dubai", 38), ("Paris", 22), ("Tokyo", 26)]
warm_cities = []
hottest_city = ("", -999)

for city, temp in weather:
    if temp > 25:
        warm_cities.append(city)
    if temp > hottest_city[1]:
        hottest_city = (city, temp)

print("=== City Weather & Temperature Analyzer ===")
print(f"Cities warmer than 25°C: {warm_cities}")
print(f"Hottest City: {hottest_city[0]} ({hottest_city[1]}°C)")

# ==========================================
#   Event Badge Deduplicator & VIP Sorter
# ==========================================

raw_badges = [105, 42, 105, 88, 120, 42, 99, 130]
unique_badges = set(raw_badges)

vip_guests = []
regular_guests = []

for badge in unique_badges:
    if badge >= 100:
        vip_guests.append(badge)
    else:
        regular_guests.append(badge)

print("=== Event Badge Deduplicator & VIP Sorter ===")
print(f"VIP Guests (>=100): {vip_guests}")
print(f"Regular Guests (<100): {regular_guests}")


