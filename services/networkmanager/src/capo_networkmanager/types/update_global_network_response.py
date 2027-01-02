"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateGlobalNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.global_network


class UpdateGlobalNetworkResponse(TypedDict, closed=True):
    global_network: NotRequired[
        "capo_networkmanager.types.global_network.GlobalNetwork"
    ]
    """<p>Information about the global network object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGlobalNetworkResponse:
    out: UpdateGlobalNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetwork") is not None:
        import capo_networkmanager.types.global_network

        out["global_network"] = (
            capo_networkmanager.types.global_network._deserialize_json(
                data["GlobalNetwork"]
            )
        )
    return out
