"""Generated from Smithy shape ``com.amazonaws.cloudextensions#Interface``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudextensions.types.interface_id


class Interface(TypedDict, closed=True):
    id: "capo_cloudextensions.types.interface_id.InterfaceId"
    """A unique identifier for this interface within the extension's configuration."""


# --- restJson1 ser/de ---
def serialize_json(value: Interface) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    return out


def deserialize_json(data: dict) -> Interface:
    out: Interface = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
