import os
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r") as f:
            text = f.read()
            text = text.replace(":sad:", ":(")
            text = text.replace(":confused:", "o_O?")
            text = text.replace(":angry:", ">:(")
            text = text.replace(":dead:", "X_X")
            text = text.replace(":pineapple:", "🍍")
            text = text.replace(":b:", "\033[1m")
            text = text.replace(":/b:", "\033[0m")
            print(text)
