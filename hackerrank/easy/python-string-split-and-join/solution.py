def split_and_join(line):
    jn = "-".join(line.split())
    return jn

if __name__ == '__main__':
    line = input()
    result = split_and_join(line)
    print(result)