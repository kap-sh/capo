"""Generated from Smithy shape ``com.amazonaws.m2#PrimaryKey``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.integer


class PrimaryKey(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>A name for the Primary Key.</p>"""
    offset: "capo_m2.types.integer.Integer"
    """<p>A positive integer value representing the offset to mark the start of the primary key in the record byte array.</p>"""
    length: "capo_m2.types.integer.Integer"
    """<p>A strictly positive integer value representing the length of the primary key. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrimaryKey) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    out["offset"] = value.get("offset", 0)
    out["length"] = value.get("length", 0)
    return out


def _deserialize_json(data: dict) -> PrimaryKey:
    out: PrimaryKey = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("offset") is not None:
        out["offset"] = data["offset"]
    else:
        out["offset"] = 0
    if data.get("length") is not None:
        out["length"] = data["length"]
    else:
        out["length"] = 0
    return out
