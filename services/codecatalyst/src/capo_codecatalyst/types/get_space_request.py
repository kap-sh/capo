"""Generated from Smithy shape ``com.amazonaws.codecatalyst#GetSpaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.name_string


class GetSpaceRequest(TypedDict, closed=True):
    name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSpaceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSpaceRequest:
    out: GetSpaceRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    return out
