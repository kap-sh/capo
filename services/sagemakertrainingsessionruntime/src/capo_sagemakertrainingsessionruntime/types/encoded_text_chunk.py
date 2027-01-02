"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#EncodedTextChunk``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_type
    import capo_sagemakertrainingsessionruntime.types.integer_list


class EncodedTextChunk(TypedDict, closed=True):
    tokens: "capo_sagemakertrainingsessionruntime.types.integer_list.IntegerList"
    """<p>The token IDs representing the encoded text.</p>"""
    type: "capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_type.EncodedTextChunkType"
    """<p>The type of the chunk encoding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncodedTextChunk) -> dict:
    out: dict = {}
    import capo_sagemakertrainingsessionruntime.types.integer_list

    out["tokens"] = (
        capo_sagemakertrainingsessionruntime.types.integer_list._serialize_json(
            value["tokens"]
        )
    )
    import capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_type

    out["type"] = (
        capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_type._serialize_json(
            value["type"]
        )
    )
    return out
