"""Generated from Smithy shape ``com.amazonaws.wickr#GetBotsCountRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_id


class GetBotsCountRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which to retrieve bot counts.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetBotsCountRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetBotsCountRequest:
    out: GetBotsCountRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    return out
