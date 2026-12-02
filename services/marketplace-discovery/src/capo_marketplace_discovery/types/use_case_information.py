"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#UseCaseInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string


class UseCaseInformation(TypedDict, closed=True):
    display_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The human-readable name of the use case.</p>"""
    value: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The machine-readable identifier of the use case.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UseCaseInformation) -> dict:
    out: dict = {}
    out["displayName"] = value["display_name"]
    out["value"] = value["value"]
    return out


def deserialize_json(data: dict) -> UseCaseInformation:
    out: UseCaseInformation = {}  # type: ignore[typeddict-item]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    return out
