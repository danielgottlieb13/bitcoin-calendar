# ₿ Bitcoin Calendar

A subscribable calendar of Bitcoin milestones, anniversaries, and culture.
No crypto — just Bitcoin.

## Subscribe (Apple Calendar)

One click:

**[webcal://raw.githubusercontent.com/danielgottlieb13/bitcoin-calendar/main/bitcoin.ics](webcal://raw.githubusercontent.com/danielgottlieb13/bitcoin-calendar/main/bitcoin.ics)**

Or manually: Calendar → File → New Calendar Subscription… and paste:

```
https://raw.githubusercontent.com/danielgottlieb13/bitcoin-calendar/main/bitcoin.ics
```

Set auto-refresh to weekly. Works with Google Calendar and Outlook too
(add by URL).

## What's in it

- **Annual holidays & anniversaries** (24): Genesis Block Day, Whitepaper Day,
  Pizza Day, Infinity Day, Running Bitcoin Day, HODL Day, all four halvings,
  SegWit & Taproot activations, Hal Finney's birthday and remembrance day,
  Satoshi's birthday and sign-off, and more.
- **Future milestones** (estimates, marked as such): Block 1,000,000
  (~May 2027), the 5th halving at block 1,050,000 (~April 2028), and the
  last bitcoin (circa 2140).

Future dates are projected from the ~10 minute block interval and drift with
hashrate; they get refined here as they approach, and subscribers pick up
updates automatically.

## Updating

Edit the `EVENTS` list in `generate.py`, then:

```sh
python3 generate.py
git commit -am "Update events" && git push
```
