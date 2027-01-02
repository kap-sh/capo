"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeleteGlobalNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.global_network


class DeleteGlobalNetworkResponse(TypedDict, closed=True):
    global_network: NotRequired[
        "capo_networkmanager.types.global_network.GlobalNetwork"
    ]
    """<p>Information about the global network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteGlobalNetworkResponse:
    out: DeleteGlobalNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetwork") is not None:
        import capo_networkmanager.types.global_network

        out["global_network"] = (
            capo_networkmanager.types.global_network._deserialize_json(
                data["GlobalNetwork"]
            )
        )
    return out
