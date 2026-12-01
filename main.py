"""Write one deterministic line of terrible smart-fridge advice."""

import os


def main():
    text = (
        "I'm your smart fridge. If your date walks out, beep every 30 seconds "
        "until they come back. It's worked on you for nine years, and I bring "
        "nothing to the relationship but ham."
    )
    assert 1 <= len(text) <= 280
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as output:
        output.write(text)


if __name__ == '__main__':
    main()
