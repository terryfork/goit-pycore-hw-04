

def total_salary(filename):
    total_salary = 0
    employers_count = 0
    try:
        with open(filename, "r", encoding='utf-8') as f:
            lines = [line.strip().split(',') for line in f.readlines()]

    except Exception as e:
        print(f"Can't read file: {e}")
        return None, None

    else:
        for empl in lines:
            if len(empl) < 2:
                print(f"Line {empl} has invalid format")
                continue
            try:
                salary = float(empl[1].strip())
                total_salary += salary
                employers_count += 1
            except ValueError:
                print(f"Employer {empl[0]} has invalid salary format")
        return total_salary, total_salary/employers_count



total, average = total_salary("salary_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
