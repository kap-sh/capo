"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateNetworkScopeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_networkmanager.errors import DeserializationError

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope


class UpdateNetworkScopeResponse(TypedDict, closed=True):
    network_scope: "capo_networkmanager.types.network_scope.NetworkScope"
    """<p>Information about the network scope.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateNetworkScopeResponse) -> dict:
    out: dict = {}
    import capo_networkmanager.types.network_scope

    out["NetworkScope"] = capo_networkmanager.types.network_scope.serialize_json(
        value["network_scope"]
    )
    return out


def deserialize_json(data: dict) -> UpdateNetworkScopeResponse:
    out: UpdateNetworkScopeResponse = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScope") is not None:
        import capo_networkmanager.types.network_scope

        out["network_scope"] = capo_networkmanager.types.network_scope.deserialize_json(
            data["NetworkScope"]
        )
    else:
        raise DeserializationError("UpdateNetworkScopeResponse.network_scope required")
    return out
