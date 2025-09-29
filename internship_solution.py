"""
Template for Text Processing Internship Assignment
Uses only: if, while, for, variables, functions, and string slicing
No built-in string methods (split/lower/format/etc.), no third-party libraries
Allowed built-ins: len(), print(), input()
"""

# ---------------------------
# Small helper functions
# ---------------------------

def to_lower_ascii(s):
    # manual lowercase using ASCII
    out = ""
    i = 0
    while i < len(s):
        ch = s[i]
        if 'A' <= ch <= 'Z':
            out += chr(ord(ch) + 32)
        else:
            out += ch
        i += 1
    return out

def split_by_space(s):
    # manual split on spaces; consecutive spaces collapse
    words = []
    cur = ""
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == ' ':
            if len(cur) > 0:
                words.append(cur)
                cur = ""
        else:
            cur += ch
        i += 1
    if len(cur) > 0:
        words.append(cur)
    return words

def split_by_colon(s):
    # manual split by ':'
    parts = []
    cur = ""
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == ':':
            parts.append(cur)
            cur = ""
        else:
            cur += ch
        i += 1
    parts.append(cur)
    return parts

def is_all_digits(s):
    if len(s) == 0:
        return False
    i = 0
    while i < len(s):
        if not ('0' <= s[i] <= '9'):
            return False
        i += 1
    return True

def is_name_letters_spaces(s):
    if len(s) == 0:
        return False
    i = 0
    while i < len(s):
        ch = s[i]
        if not (('A' <= ch <= 'Z') or ('a' <= ch <= 'z') or ch == ' '):
            return False
        i += 1
    return True

def is_salary_number(s):
    # digits with at most one dot; at least one digit overall
    if len(s) == 0:
        return False
    dot_count = 0
    digit_found = False
    i = 0
    while i < len(s):
        ch = s[i]
        if ch == '.':
            dot_count += 1
            if dot_count > 1:
                return False
        elif '0' <= ch <= '9':
            digit_found = True
        else:
            return False
        i += 1
    return digit_found

def parse_salary_to_float(s):
    # manual parse without float()
    i = 0
    n = len(s)
    int_part = 0
    frac_part = 0
    frac_scale = 1
    seen_dot = False

    while i < n and s[i] != '.':
        int_part = int_part * 10 + (ord(s[i]) - ord('0'))
        i += 1

    if i < n and s[i] == '.':
        seen_dot = True
        i += 1
        while i < n:
            frac_part = frac_part * 10 + (ord(s[i]) - ord('0'))
            frac_scale *= 10
            i += 1

    if seen_dot and frac_scale > 1:
        return int_part + (frac_part / frac_scale)
    else:
        return int_part * 1.0

def format_two_decimals(x):
    # round to nearest cent and render as "123.45"
    cents = int(x * 100 + 0.5)
    whole = cents // 100
    rem = cents % 100

    # whole -> string
    if whole == 0:
        s_whole = "0"
    else:
        tmp = whole
        rev = ""
        while tmp > 0:
            rev += chr(ord('0') + (tmp % 10))
            tmp //= 10
        # reverse rev
        s_whole = ""
        i = len(rev) - 1
        while i >= 0:
            s_whole += rev[i]
            i -= 1

    tens = rem // 10
    ones = rem % 10
    return s_whole + "." + chr(ord('0') + tens) + chr(ord('0') + ones)

# ---------------------------
# Task 1: analyze_text
# ---------------------------

def analyze_text(text):
    """
    Analyze text and return statistics
    Returns dict with word_count, sentence_count, vowel_count, digit_count
    """
    result = {
        'word_count': 0,
        'sentence_count': 0,
        'vowel_count': 0,
        'digit_count': 0
    }

    if len(text) == 0:
        return result

    vowels = "aeiouAEIOU"

    in_word = False
    i = 0
    while i < len(text):
        ch = text[i]

        # sentence enders
        if ch == '.' or ch == '!' or ch == '?':
            result['sentence_count'] += 1

        # vowels
        j = 0
        is_v = False
        while j < len(vowels):
            if ch == vowels[j]:
                is_v = True
                break
            j += 1
        if is_v:
            result['vowel_count'] += 1

        # digits
        if '0' <= ch <= '9':
            result['digit_count'] += 1

        # words (collapse consecutive spaces)
        if ch != ' ' and not in_word:
            result['word_count'] += 1
            in_word = True
        elif ch == ' ':
            in_word = False

        i += 1

    return result

# ---------------------------
# Task 2: classify_feedback
# ---------------------------

def classify_feedback(feedback_text):
    """
    Classify feedback as POSITIVE, NEGATIVE, or NEUTRAL
    """
    positive_words = ["good", "great", "excellent", "amazing", "love", "best", "wonderful", "fantastic"]
    negative_words = ["bad", "terrible", "awful", "hate", "worst", "horrible", "disappointing", "poor"]

    lower_text = to_lower_ascii(feedback_text)

    # manual split on spaces
    words = split_by_space(lower_text)

    positive_count = 0
    negative_count = 0

    i = 0
    while i < len(words):
        w = words[i]
        # check positive list
        j = 0
        matched_pos = False
        while j < len(positive_words):
            if w == positive_words[j]:
                positive_count += 1
                matched_pos = True
                break
            j += 1
        if not matched_pos:
            # check negative list
            j = 0
            while j < len(negative_words):
                if w == negative_words[j]:
                    negative_count += 1
                    break
                j += 1
        i += 1

    if positive_count > negative_count:
        return "POSITIVE"
    elif negative_count > positive_count:
        return "NEGATIVE"
    else:
        return "NEUTRAL"

# ---------------------------
# Task 3: validate_employee_data
# ---------------------------

def validate_employee_data(data_string):
    """
    Validate employee data string format: ID:NAME:DEPARTMENT:SALARY
    """
    if len(data_string) == 0:
        return False

    parts = split_by_colon(data_string)

    # Must have exactly 4 parts
    if len(parts) != 4:
        return False

    emp_id, name, department, salary = parts[0], parts[1], parts[2], parts[3]

    # ID: exactly 6 digits
    if not (len(emp_id) == 6 and is_all_digits(emp_id)):
        return False

    # NAME: only letters and spaces
    if not is_name_letters_spaces(name):
        return False

    # DEPARTMENT: uppercase exact match
    valid_departments = ["HR", "IT", "FINANCE", "MARKETING", "OPERATIONS"]
    ok = False
    i = 0
    while i < len(valid_departments):
        if department == valid_departments[i]:
            ok = True
            break
        i += 1
    if not ok:
        return False

    # SALARY: digits with at most one dot
    if not is_salary_number(salary):
        return False

    return True

# ---------------------------
# Task 4: generate_summary_report
# ---------------------------

def generate_summary_report(employee_records):
    """
    Generate summary report from valid employee records
    """
    if len(employee_records) == 0:
        return "Total Employees: 0\nAverage Salary: 0.00\nLargest Department: None\nHighest Paid Department: None"

    # We will only include VALID records
    depts = ["HR", "IT", "FINANCE", "MARKETING", "OPERATIONS"]
    dept_counts = [0, 0, 0, 0, 0]
    dept_totals = [0.0, 0.0, 0.0, 0.0, 0.0]

    total_employees = 0
    total_salary = 0.0

    i = 0
    while i < len(employee_records):
        rec = employee_records[i]
        if validate_employee_data(rec):
            parts = split_by_colon(rec)  # guaranteed 4 parts here
            department = parts[2]
            salary_val = parse_salary_to_float(parts[3])

            total_employees += 1
            total_salary += salary_val

            # bump dept stats
            j = 0
            while j < len(depts):
                if department == depts[j]:
                    dept_counts[j] += 1
                    dept_totals[j] += salary_val
                    break
                j += 1
        # invalid records are skipped
        i += 1

    if total_employees == 0:
        return "Total Employees: 0\nAverage Salary: 0.00\nLargest Department: None\nHighest Paid Department: None"

    # overall average salary
    avg_salary = total_salary / total_employees
    avg_salary_str = format_two_decimals(avg_salary)

    # largest department(s) by headcount
    max_count = 0
    k = 0
    while k < len(dept_counts):
        if dept_counts[k] > max_count:
            max_count = dept_counts[k]
        k += 1

    largest_depts = []
    k = 0
    while k < len(depts):
        if dept_counts[k] == max_count and max_count > 0:
            largest_depts.append(depts[k])
        k += 1

    # selection-sort largest_depts alphabetically
    a = 0
    while a < len(largest_depts):
        min_idx = a
        b = a + 1
        while b < len(largest_depts):
            s1 = largest_depts[min_idx]
            s2 = largest_depts[b]
            # manual lexicographic compare
            p = 0
            less = False
            greater = False
            while p < len(s1) and p < len(s2):
                if s1[p] < s2[p]:
                    less = True
                    break
                if s1[p] > s2[p]:
                    greater = True
                    break
                p += 1
            if not less and not greater:
                # same prefix; shorter is "smaller"
                if len(s1) > len(s2):
                    greater = True
            if greater:
                min_idx = b
            b += 1
        # swap
        tmp = largest_depts[a]
        largest_depts[a] = largest_depts[min_idx]
        largest_depts[min_idx] = tmp
        a += 1

    # build largest_dept_str
    if len(largest_depts) == 0:
        largest_dept_str = "None"
    elif len(largest_depts) == 1:
        largest_dept_str = largest_depts[0]
    else:
        largest_dept_str = ""
        t = 0
        while t < len(largest_depts):
            largest_dept_str += largest_depts[t]
            if t != len(largest_depts) - 1:
                largest_dept_str += ", "
            t += 1
        largest_dept_str += " (tie)"

    # highest paid department (by avg salary)
    highest_avg = -1.0
    highest_dept = "None"
    k = 0
    while k < len(depts):
        if dept_counts[k] > 0:
            avg_k = dept_totals[k] / dept_counts[k]
            if avg_k > highest_avg:
                highest_avg = avg_k
                highest_dept = depts[k]
        k += 1

    return "Total Employees: " + str(total_employees) + "\n" + \
           "Average Salary: " + avg_salary_str + "\n" + \
           "Largest Department: " + largest_dept_str + "\n" + \
           "Highest Paid Department: " + highest_dept

# ---------------------------
# Demo
# ---------------------------

def main():
    """
    Demonstrate all functions with sample data
    """
    print("=== Text Processing System Demo ===\n")

    # Test analyze_text
    print("1. Text Analysis:")
    sample_text = "Hello world! How are you today? I have 5 cats."
    result = analyze_text(sample_text)
    print(f"Text: '{sample_text}'")
    print(f"Analysis: {result}\n")

    # Test classify_feedback
    print("2. Feedback Classification:")
    feedback = "The service was excellent and amazing!"
    classification = classify_feedback(feedback)
    print(f"Feedback: '{feedback}'")
    print(f"Classification: {classification}\n")

    # Test validate_employee_data
    print("3. Employee Data Validation:")
    valid_data = "123456:John Doe:IT:75000.50"
    invalid_data = "12345:John123:INVALID:75000.50.25"
    print(f"Valid data: '{valid_data}' -> {validate_employee_data(valid_data)}")
    print(f"Invalid data: '{invalid_data}' -> {validate_employee_data(invalid_data)}\n")

    # Test generate_summary_report
    print("4. Summary Report Generation:")
    sample_records = [
        "123456:John Doe:IT:80000",
        "789012:Jane Smith:IT:70000",
        "111111:Bob Johnson:HR:60000",
        "222222:Alice Brown:FINANCE:90000"
    ]
    report = generate_summary_report(sample_records)
    print("Sample employee records processed:")
    print(report)

if __name__ == "__main__":
    main()
