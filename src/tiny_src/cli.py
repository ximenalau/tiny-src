import argparse

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument('--name', default='tiny_src')
    args = p.parse_args()
    print(args.name)

if __name__ == '__main__':
    main()
