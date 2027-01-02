"""Generated from Smithy shape ``com.amazonaws.mgn#SplitConstruct``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.cidr_block


class SplitConstruct(TypedDict, closed=True):
    cidr_block: NotRequired["capo_mgn.types.cidr_block.CidrBlock"]
    """<p>The CIDR block for the split construct.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SplitConstruct) -> dict:
    out: dict = {}
    if "cidr_block" in value:
        out["cidrBlock"] = value["cidr_block"]
    return out
