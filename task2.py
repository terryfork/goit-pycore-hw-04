

def get_cats_info(filename):
    cats = []
    try:
        with open(filename, "r", encoding='utf-8') as f:
            lines = [line.strip().split(',') for line in f.readlines()]

    except Exception as e:
        print(f"Can't read file: {e}")
        return None
    else:
        for cat in lines:
            if len(cat) < 3:
                print(f"Line {cat} has invalid format")
                continue
            try:
                age = int(cat[2].strip())
            except ValueError:
                print(f"Cat {cat[1]} has invalid age format")
                age = 0
            cats.append({'id': cat[0], 'name': cat[1], 'age': age})

        return cats


cats_list = get_cats_info("cats_file.txt")
print(cats_list)
