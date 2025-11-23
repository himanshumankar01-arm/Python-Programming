def main():
    a = 5
    b = 7
    c = 9

    a += b
    b += a
    c -= b

    print(f"{a}\t{b}\t{c}")

main()
