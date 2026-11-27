import random, string, sys, logging


def generator():
    try:

        combination = string.ascii_letters + string.punctuation + string.octdigits

        execute = "--execute" in sys.argv

        if len(sys.argv) > 1 and not sys.argv[1].startswith("--"):
            length = int(sys.argv[1])
        else:
            length = 15

        password = ""
        password_for = (
            sys.argv[2]
            if len(sys.argv) > 2 and not sys.argv[2].startswith("--")
            else "Un-known"
        )

        for i in range(length):
            password += random.choice(combination)
        if not execute:
            print(f"Password:{password}")
            return None, None
        return password, password_for
    except Exception as e:
        logging.error(f"error generating password:{e}")
        return None, None


if __name__ == "__main__":
    generator()
