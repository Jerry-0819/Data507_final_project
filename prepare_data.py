"""Recreate the included six-intent CSV files from PolyAI's Hugging Face release."""
import json
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen

import pyarrow.parquet as pq

REVISION = "1846984189f2bc0ac51c6fc3a600fa9e1714e0c6"
LABELS = {"pending_transfer", "failed_transfer", "declined_transfer",
          "pending_card_payment", "declined_card_payment", "card_payment_fee_charged"}


def extract(raw, destination):
    table = pq.read_table(raw)
    metadata = json.loads(table.schema.metadata[b"huggingface"])
    names = metadata["info"]["features"]["label"]["names"]
    frame = table.to_pandas()
    frame["category"] = frame["label"].map(dict(enumerate(names)))
    frame.loc[frame.category.isin(LABELS), ["text", "category"]].to_csv(destination, index=False)


if __name__ == "__main__":
    directory = Path(__file__).resolve().parent / "data"
    directory.mkdir(exist_ok=True)
    for split in ("train", "test"):
        url = (f"https://huggingface.co/datasets/PolyAI/banking77/resolve/{REVISION}"
               f"/data/{split}-00000-of-00001.parquet")
        with urlopen(url, timeout=90) as response:
            extract(BytesIO(response.read()), directory / f"{split}.csv")
