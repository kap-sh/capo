"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Interface``."""

from typing_extensions import NotRequired, TypedDict


class Interface(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p> The name of the VPC interface.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Interface:
    out: Interface = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
