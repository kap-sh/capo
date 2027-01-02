"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#PutMetadataFlagBody``."""

from typing_extensions import TypedDict


class PutMetadataFlagBody(TypedDict, closed=True):
    new_value: "str"
    """<p>The new information to store.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutMetadataFlagBody) -> dict:
    out: dict = {}
    out["newValue"] = value["new_value"]
    return out
