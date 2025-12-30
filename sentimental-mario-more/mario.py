import cs50


def main():
    while True:
        h = cs50.get_int("Height: ")  # keep asking for height input
        if h > 0 and h <= 8:  # untill a valid value is provvided
            break  # once given quit the loop
    size = range(h)  # size for loop iteration
    for r in size:  # r = row
        for c in size:  # c = column
            # print empty space or left hash since it prints left to right
            print(" ", end="") if c < h - r - 1 else print("#", end="")
        print("  ", end="")  # double space gap
        for c in size:  # c = column
            if c <= r:  # only print hash since no empty space is needed on the right
                print("#", end="")  # right hash
        print()  # newline


main()
