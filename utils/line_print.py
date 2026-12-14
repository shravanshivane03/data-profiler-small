def header(text="", length=100):
    if text == "":
        print("#"*100)
    else:
        remaining = length - len(text) - 2
        left = remaining // 2
        right = remaining - left

        print("#" * left, text, "#" * right)

def linebreaker():
    print("-"*100)