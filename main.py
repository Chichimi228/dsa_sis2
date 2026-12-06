from src.analysis import analyze
from src.api_client import collect
from src.cleaner import clean, summarize
from src.consumer import consume
from src.loader import load, verify
from src.producer import produce
from src.validator import validate

print("----------COLLECTING----------")
raw = collect()
print("----------PRODUCING----------")
sent = produce()
print("----------CONSUMING----------")
consumed = consume(expected=sent)
print("----------VALIDATING----------")
valid, invalid = validate(consumed)
print("----------CLEANING----------")
df = clean(valid)
summarize(df)

print("load 1")
load(df)
print("load 2")
inserted, total = load(df)
verify()
analyze()

print("\n--- summary ---")
print("collected:", len(raw))
print("published:", sent)
print("consumed:", len(consumed))
print("valid:", len(valid), "invalid:", len(invalid), "(3 test)")
print("after cleaning:", len(df))
print("in db:", total, "| new rows on 2nd load:", inserted)
