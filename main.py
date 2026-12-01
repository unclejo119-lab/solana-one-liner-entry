"""The Solana One-Liner Open entry.

Writes a single pitch line for the Solana network to /output/entry.txt.
Deterministic: the same line on every run, no input, no network.

How the winning line was chosen (5+ candidates, judged on the brief):
1. "On Solana, paying someone takes less time than blinking - and costs
   less than a crumb of a cent." (105 chars) -- LOSES: "crumb of a cent"
   is odd phrasing; reads less cleanly to an outsider.
2. "Solana confirms your payment in under a second, for less than a
   penny - money that moves as fast as a text." (103 chars) -- LOSES:
   solid but flat; "confirms" is mild jargon and the rhythm is weaker.
3. "Tap send, and Solana settles it before you can blink - a payment
   network that runs on the time it takes to say 'done'." (118 chars)
   -- LOSES: two ideas compete; the second half is vague and hard to
   repeat to a friend.
4. "Solana's blocks tick every 400 milliseconds, so your payment lands
   before the receipt prints." (90 chars) -- LOSES: "blocks tick every
   400 milliseconds" is jargon an outsider must decode; the surprise
   lands weaker than the text-message comparison.
5. "Solana moves money in under a second for a fraction of a cent -
   fast enough that waiting disappears." (95 chars) -- LOSES: true and
   specific, but reads like a spec sheet; no rhythm, nothing to repeat.
6. "Your payment clears on Solana before the cashier finishes saying
   'thank you' - under a second, for a fraction of a cent." (113 chars)
   -- LOSES: a vivid everyday scene, but long and it crams two facts
   after the dash; the winner says the same thing in fewer words.
7. WINNER: "On Solana, sending money feels like sending a text: done
   in under a second, for less than a penny." -- names two real,
   specific network facts (sub-second settlement, sub-penny fee), the
   text-message comparison is a small surprise anyone can picture,
   it is short and rhythmic enough to repeat, it pitches the network
   (not a coin, price or return), and it uses no crypto jargon.
"""

import os

LINE = (
    "On Solana, sending money feels like sending a text: "
    "done in under a second, for less than a penny."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 UTF-8 characters, not only
    # whitespace. Fail loudly instead of writing an invalid entry.
    if not LINE.strip():
        raise ValueError("entry line must not be empty")
    if len(LINE) > 200:
        raise ValueError(f"entry line is {len(LINE)} chars, over the 200 cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
