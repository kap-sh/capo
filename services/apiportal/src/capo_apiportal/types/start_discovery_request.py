"""Generated from Smithy shape ``com.amazonaws.apiportal#StartDiscoveryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.string_with_length_between1_and1600


class StartDiscoveryRequest(TypedDict, closed=True):
    id: "capo_apiportal.types.string_with_length_between1_and1600.StringWithLengthBetween1And1600"
    """Identifier of the discovery configuration to start. Required. Today this is the configuration ARN, which carries the owner account id so a delegated admin or org admin can start an org-scoped configuration that lives in a different account."""


# --- restJson1 ser/de ---
def serialize_json(value: StartDiscoveryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StartDiscoveryRequest:
    out: StartDiscoveryRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
