"""Generated from Smithy shape ``com.amazonaws.ebs#Block``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ebs.types.block_index
    import capo_ebs.types.block_token


class Block(TypedDict, closed=True):
    block_index: NotRequired["capo_ebs.types.block_index.BlockIndex"]
    """<p>The block index.</p>"""
    block_token: NotRequired["capo_ebs.types.block_token.BlockToken"]
    """<p>The block token for the block index.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Block:
    out: Block = {}  # type: ignore[typeddict-item]
    if data.get("BlockIndex") is not None:
        out["block_index"] = data["BlockIndex"]
    if data.get("BlockToken") is not None:
        out["block_token"] = data["BlockToken"]
    return out
