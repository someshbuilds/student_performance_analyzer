from main import validate_score, compute_grade

print("TC01:", compute_grade(92.5))
print("TC02:", validate_score(-15.0))
print("TC03:", validate_score('absent'))