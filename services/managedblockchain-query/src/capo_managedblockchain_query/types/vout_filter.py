"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#VoutFilter``."""

from typing_extensions import TypedDict


class VoutFilter(TypedDict, closed=True):
    vout_spent: "bool"
    """<p>Specifies if the transaction output is spent or unspent.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VoutFilter) -> dict:
    out: dict = {}
    out["voutSpent"] = value["vout_spent"]
    return out
