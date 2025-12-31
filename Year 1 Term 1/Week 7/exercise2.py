import os

def write_names(filename, names_list):
    with open(filename, 'w') as f:
        for name in names_list:
            f.write(f"{name}\n")

write_names("names2.txt", ['Billy', 'Bobby'])

def reads_names(filename):
    lines_list = []
    with open(filename, 'r') as f:
        lines = f.readlines()
        for line in lines:
            lines_list.append(line.strip())
    return lines_list

reads_names("names2.txt")


def append_names(filename, names_list):
    with open(filename, 'a') as f:
        for name in names_list:
            f.write(f"{name}\n")

append_names("names2.txt", ['Rob', 'Scotty'])

def count_names(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
        return len(lines)

count_names("names2.txt")

def delete_file(filename):
    os.remove(filename)

def search_name(filename, name):
    line_num = 0
    with open(filename, 'r') as f:
        lines = f.readlines()
        for line in lines:
            print(line)
            line_num += 1
            if line == name:
                return line_num
            
search_name = search_name("names2.txt", "Bobby")
print(search_name)