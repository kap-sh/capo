"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkFunctionGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string


class NetworkFunctionGroup(TypedDict, closed=True):
    name: NotRequired["capo_networkmanager.types.constrained_string.ConstrainedString"]
    """<p>The name of the network function group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkFunctionGroup:
    out: NetworkFunctionGroup = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
