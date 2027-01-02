"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateCoreNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network


class CreateCoreNetworkResponse(TypedDict, closed=True):
    core_network: NotRequired["capo_networkmanager.types.core_network.CoreNetwork"]
    """<p>Returns details about a core network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCoreNetworkResponse:
    out: CreateCoreNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetwork") is not None:
        import capo_networkmanager.types.core_network

        out["core_network"] = capo_networkmanager.types.core_network._deserialize_json(
            data["CoreNetwork"]
        )
    return out
