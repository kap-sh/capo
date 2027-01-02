"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FieldForReranking``."""

from typing_extensions import TypedDict


class FieldForReranking(TypedDict, closed=True):
    field_name: "str"
    """<p>The name of a metadata field to include in or exclude from consideration when reranking.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FieldForReranking) -> dict:
    out: dict = {}
    out["fieldName"] = value["field_name"]
    return out
