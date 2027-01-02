"""Generated from Smithy shape ``com.amazonaws.managedblockchainquery#ContractMetadata``."""

from typing_extensions import NotRequired, TypedDict


class ContractMetadata(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the token contract.</p>"""
    symbol: NotRequired["str"]
    """<p>The symbol of the token contract.</p>"""
    decimals: NotRequired["int"]
    """<p>The decimals used by the token contract.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ContractMetadata:
    out: ContractMetadata = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("symbol") is not None:
        out["symbol"] = data["symbol"]
    if data.get("decimals") is not None:
        out["decimals"] = data["decimals"]
    return out
