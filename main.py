from resolveSystem import resolveSystem

if __name__ == "__main__":
    prob = {"A": 0.98, "B": 0.97, "C": 0.96, "D": 0.95, "F": 0.90, "G": 0.93, "H": 0.92}

    print(resolveSystem("1A&B1", prob.copy()))
    print(resolveSystem("1 2C2 | 3D3 1", prob.copy()))
    print(resolveSystem("1 2A&B2 & 3 4C4 | 5D5 3 1", prob.copy()))
    print(resolveSystem("1 2 3A3|4B4 2 | 5 6C6|7D7 5 1", prob.copy()))
    print(resolveSystem("1 2A&B2 & 3 4C4|5C5|6C6 3 & 7 8F8|9G&H9 7 1", prob.copy()))
