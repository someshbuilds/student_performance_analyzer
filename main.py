# File: main.py
# Driver application importing performance_analyzer package

def validate_score(score):
    try:
        val = float(score)
        if 0.0 <= val <= 100.0:
            return True, val
        return False, 0.0
    except (ValueError, TypeError):
        return False, 0.0

def compute_grade(score):
    if score >= 90.0: return 'O', 10
    elif score >= 80.0: return 'A+', 9
    elif score >= 70.0: return 'A', 8
    elif score >= 60.0: return 'B+', 7
    elif score >= 50.0: return 'B', 6
    elif score >= 40.0: return 'C', 5
    else: return 'F', 0

def analyze_class(records):
    valid_scores = [r['score'] for r in records if r['valid']]
    if not valid_scores: return 0.0, 0.0
    avg = sum(valid_scores) / len(valid_scores)
    pass_pct = (sum(1 for s in valid_scores if s >= 40.0) / len(valid_scores)) * 100.0
    return round(avg, 2), round(pass_pct, 2)

if __name__ == '__main__':
    data = [('Asha', 92.5), ('Rohan', 38.0), ('Invalid', -15.0)]
    processed = [{'name': n, 'score': s, 'valid': validate_score(s)[0]} for n, s in data]

    for r in processed:
        if r['valid']:
            grade, gpa = compute_grade(r['score'])
            print(r['name'], '->', grade, gpa)
        else:
            print(r['name'], '-> Invalid score, rejected')

    print('Class Analytics:', analyze_class(processed))