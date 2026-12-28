if __name__ == '__main__':
    student = dict()
    for _ in range(int(input())):
        name = input()
        score = float(input())
        student[name]=score
    scores = sorted(set(student.values()))
    seclow = scores[1]
    result = []
    for name, score in student.items():
        if score == seclow:
            result.append(name)
        result.sort()
    for name in result:
        print(name)
        
        
