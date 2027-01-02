"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#ModelInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_list


class ModelInput(TypedDict, closed=True):
    chunks: "capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_list.EncodedTextChunkList"
    """<p>The ordered list of encoded text chunks forming the input sequence.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ModelInput) -> dict:
    out: dict = {}
    import capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_list

    out["chunks"] = (
        capo_sagemakertrainingsessionruntime.types.encoded_text_chunk_list._serialize_json(
            value["chunks"]
        )
    )
    return out
