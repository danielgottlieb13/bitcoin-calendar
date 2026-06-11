#!/usr/bin/env python3
"""Generate bitcoin.ics — a Bitcoin milestones & culture calendar feed.

Edit the EVENTS list below, run `python3 generate.py`, commit and push.
Subscribers pick up changes automatically.
"""

from datetime import date, datetime, timezone

CALNAME = "Bitcoin Calendar"
CALDESC = (
    "Bitcoin milestones, anniversaries, and culture. "
    "No crypto — just Bitcoin. Future milestones are estimates "
    "based on the ~10 minute block interval."
)

# (date, recurs_yearly, title, description)
EVENTS = [
    # ----- January -----
    (date(2009, 1, 3), True, "₿ Genesis Block Day",
     "Satoshi Nakamoto mined block 0 on January 3, 2009, embedding the "
     "headline: 'The Times 03/Jan/2009 Chancellor on brink of second "
     "bailout for banks.' Also celebrated as Proof of Keys Day — "
     "withdraw your coins and verify self-custody (not your keys, "
     "not your coins)."),
    (date(2009, 1, 9), True, "Bitcoin v0.1 Release Day",
     "Satoshi released Bitcoin v0.1 on January 9, 2009, announcing it on "
     "the cryptography mailing list. The network was live."),
    (date(2009, 1, 10), True, "Running Bitcoin Day",
     "Hal Finney tweeted the legendary 'Running bitcoin' on January 10, "
     "2009 — the first public sign that someone besides Satoshi was "
     "running the software."),
    (date(2009, 1, 12), True, "First Bitcoin Transaction Day",
     "Satoshi sent 10 BTC to Hal Finney in block 170 on January 12, 2009 "
     "— the first ever bitcoin transaction between two people."),
    # ----- February -----
    (date(2011, 2, 9), True, "Dollar Parity Day",
     "On February 9, 2011, 1 BTC reached parity with the US dollar for "
     "the first time. $1 = 1 BTC. It didn't stay there long."),
    # ----- April -----
    (date(1975, 4, 5), True, "Satoshi Nakamoto's Birthday",
     "Satoshi's P2P Foundation profile listed April 5, 1975. April 5 is "
     "a wink at Executive Order 6102 (April 5, 1933), which outlawed "
     "private gold ownership in the US; 1975 is the year Americans could "
     "legally own gold again."),
    (date(2024, 4, 20), True, "4th Halving Anniversary",
     "At block 840,000 on April 20, 2024, the block subsidy halved from "
     "6.25 to 3.125 BTC."),
    (date(2011, 4, 23), True, "Satoshi Signs Off",
     "On April 23, 2011, Satoshi sent the final known email: 'I've moved "
     "on to other things. It's in good hands with Gavin and everyone.' "
     "Then vanished, leaving Bitcoin with no leader to attack."),
    # ----- May -----
    (date(1956, 5, 4), True, "Hal Finney's Birthday",
     "Hal Finney (born May 4, 1956) — cypherpunk, creator of Reusable "
     "Proof of Work, first person to run Bitcoin alongside Satoshi, and "
     "recipient of the first bitcoin transaction."),
    (date(2020, 5, 11), True, "3rd Halving Anniversary",
     "At block 630,000 on May 11, 2020, the block subsidy halved from "
     "12.5 to 6.25 BTC."),
    (date(2010, 5, 22), True, "🍕 Bitcoin Pizza Day",
     "On May 22, 2010, Laszlo Hanyecz paid 10,000 BTC for two Papa "
     "John's pizzas — the first real-world purchase with bitcoin. The "
     "most expensive pizzas in history, and a holiday forever."),
    # ----- July -----
    (date(2016, 7, 9), True, "2nd Halving Anniversary",
     "At block 420,000 on July 9, 2016, the block subsidy halved from "
     "25 to 12.5 BTC."),
    # ----- August -----
    (date(2017, 8, 1), True, "Bitcoin Independence Day",
     "On August 1, 2017, the user-activated soft fork (UASF, BIP 148) "
     "movement came to a head and users — not miners or corporations — "
     "proved they rule Bitcoin. The climax of the Blocksize War."),
    (date(2021, 8, 21), True, "♾️ Bitcoin Infinity Day",
     "August 21 (8/21 — an 8 on its side is ∞, over 21 million: ∞/21M). "
     "Celebrates that everything divided by 21 million is Bitcoin's true "
     "exchange rate. Popularized by Knut Svanholm."),
    (date(2010, 8, 15), True, "Value Overflow Incident Anniversary",
     "On August 15, 2010, a bug let someone create 184 billion BTC in "
     "block 74,638. Satoshi and developers fixed it and forked it away "
     "within hours — the worst bug in Bitcoin's history, and proof the "
     "21M cap is defended by people, not just code."),
    (date(2017, 8, 24), True, "SegWit Activation Anniversary",
     "Segregated Witness activated at block 481,824 on August 24, 2017, "
     "fixing transaction malleability and paving the way for the "
     "Lightning Network."),
    (date(2014, 8, 28), True, "Hal Finney Remembrance Day",
     "Hal Finney passed away on August 28, 2014, after a five-year "
     "battle with ALS. He spent his final years coding with his eyes. "
     "'I'm pretty lucky overall.' Running bitcoin, forever."),
    # ----- September -----
    (date(2021, 9, 7), True, "Bitcoin Day (El Salvador)",
     "On September 7, 2021, El Salvador became the first country to "
     "adopt bitcoin as legal tender."),
    # ----- October -----
    (date(2009, 10, 5), True, "First Exchange Rate Day",
     "On October 5, 2009, New Liberty Standard published the first "
     "bitcoin exchange rate: $1 = 1,309.03 BTC, based on the cost of "
     "electricity to mine."),
    (date(2008, 10, 31), True, "📜 Whitepaper Day",
     "On October 31, 2008, Satoshi posted 'Bitcoin: A Peer-to-Peer "
     "Electronic Cash System' to the cryptography mailing list. Nine "
     "pages that changed money forever. Happy Halloween."),
    # ----- November -----
    (date(2021, 11, 14), True, "Taproot Activation Anniversary",
     "Taproot activated at block 709,632 on November 14, 2021 — "
     "Schnorr signatures, better privacy, and smarter script."),
    (date(2012, 11, 28), True, "1st Halving Anniversary",
     "At block 210,000 on November 28, 2012, the block subsidy halved "
     "for the first time: 50 to 25 BTC. The four-year heartbeat began."),
    # ----- December -----
    (date(2010, 12, 12), True, "Satoshi's Last Forum Post",
     "Satoshi's final public post on bitcointalk.org, December 12, 2010: "
     "a quiet note about denial-of-service protections. No goodbye."),
    (date(2013, 12, 18), True, "HODL Day",
     "On December 18, 2013, GameKyuubi posted 'I AM HODLING' on "
     "BitcoinTalk, whiskey in hand, mid-crash. A typo became Bitcoin's "
     "favorite investment strategy."),
    # ----- Future milestones (estimates) -----
    (date(2027, 5, 1), False, "₿ Block 1,000,000 (estimate)",
     "Bitcoin's one millionth block is projected around this date, "
     "assuming ~144 blocks/day (estimated from block 953,159 on "
     "June 10, 2026). The actual date drifts with hashrate — check "
     "a block explorer as it approaches."),
    (date(2028, 4, 13), False, "₿ 5th Halving — Block 1,050,000 (estimate)",
     "The block subsidy drops from 3.125 to 1.5625 BTC at block "
     "1,050,000, projected around this date (estimated from block "
     "953,159 on June 10, 2026). The actual date drifts with hashrate."),
    (date(2140, 1, 1), False, "₿ The Last Bitcoin (circa 2140)",
     "Around the year 2140, the block subsidy rounds to zero and the "
     "final satoshi of the ~21 million BTC supply is mined. Miners run "
     "on fees alone. See you there."),
]


def fold(line: str) -> str:
    """Fold a content line to 75-octet chunks per RFC 5545."""
    out, raw = [], line.encode("utf-8")
    while len(raw) > 75:
        cut = 75
        while cut > 0 and (raw[cut] & 0xC0) == 0x80:  # don't split UTF-8
            cut -= 1
        out.append(raw[:cut].decode("utf-8"))
        raw = b" " + raw[cut:]
    out.append(raw.decode("utf-8"))
    return "\r\n".join(out)


def esc(text: str) -> str:
    return (text.replace("\\", "\\\\").replace(";", "\\;")
            .replace(",", "\\,").replace("\n", "\\n"))


def main() -> None:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//danielgottlieb13//Bitcoin Calendar//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{esc(CALNAME)}",
        f"X-WR-CALDESC:{esc(CALDESC)}",
        "REFRESH-INTERVAL;VALUE=DURATION:P1W",
        "X-PUBLISHED-TTL:P1W",
    ]
    for d, yearly, title, desc in EVENTS:
        uid = f"{d.isoformat()}-{''.join(c for c in title if c.isalnum())[:30].lower()}@bitcoin-calendar"
        lines += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{d.strftime('%Y%m%d')}",
            f"SUMMARY:{esc(title)}",
            f"DESCRIPTION:{esc(desc)}",
            "TRANSP:TRANSPARENT",
        ]
        if yearly:
            lines.append("RRULE:FREQ=YEARLY")
        lines.append("END:VEVENT")
    lines.append("END:VCALENDAR")

    with open("bitcoin.ics", "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(fold(l) for l in lines) + "\r\n")
    print(f"Wrote bitcoin.ics with {len(EVENTS)} events.")


if __name__ == "__main__":
    main()
