"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#SingleHeader``."""

from typing_extensions import NotRequired, TypedDict


class SingleHeader(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p> The name value, limited to 64 characters. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SingleHeader) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> SingleHeader:
    out: SingleHeader = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
