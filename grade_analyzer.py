def process_scores(students):
    """
    Task 1:
    students: dict -> {name: [scores]}
    returns: {name: average_score}
    """
    averages = {}
    for name, scores in students.items():
        if scores:  # avoid division by zero
            avg = sum(scores) / len(scores)
        else:
            avg = 0.0
        averages[name] = round(avg, 2)
    return averages


def classify_grades(averages):
    """
    Task 2:
    averages: {name: average_score}
    returns: {name: (average_score, grade)}
    """
    # thresholds defined INSIDE the function
    grade_A_min = 90
    grade_B_min = 75
    grade_C_min = 60

    classified = {}
    for name, avg in averages.items():
        if avg >= grade_A_min:
            grade = "A"
        elif avg >= grade_B_min:
            grade = "B"
        elif avg >= grade_C_min:
            grade = "C"
        else:
            grade = "F"
        classified[name] = (avg, grade)
    return classified


def generate_report(classified, passing_avg=70):
    """
    Task 3:
    classified: {name: (average_score, grade)}
    passing_avg: numeric threshold for PASS
    prints formatted report and returns number of students who passed
    """
    total_students = len(classified)
    passed = 0
    failed = 0

    print("===== Student Grade Report =====")
    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed += 1
        else:
            failed += 1
        print(f"  {name} | Avg: {avg:.2f} | Grade: {grade} | Status: {status}")
    print("================================")
    print(f"  Total Students : {total_students}")
    print(f"  Passed : {passed}")
    print(f"  Failed : {failed}")

    return passed


def main():
    # Example data; you can change this or read from input
    students = {
        "Alice": [80, 90, 95, 80],
        "Bob": [60, 65, 70, 55],
        "Clara": [95, 100, 90, 100],
    }


    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified, passing_avg=70)


if __name__ == "__main__":
    main()

