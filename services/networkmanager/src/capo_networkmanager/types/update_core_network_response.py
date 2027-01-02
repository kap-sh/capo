"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateCoreNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.core_network


class UpdateCoreNetworkResponse(TypedDict, closed=True):
    core_network: NotRequired["capo_networkmanager.types.core_network.CoreNetwork"]
    """<p>Returns information about a core network update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateCoreNetworkResponse:
    out: UpdateCoreNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("CoreNetwork") is not None:
        import capo_networkmanager.types.core_network

        out["core_network"] = capo_networkmanager.types.core_network._deserialize_json(
            data["CoreNetwork"]
        )
    return out
