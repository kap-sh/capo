"""Generated from Smithy shape ``com.amazonaws.wickr#GetOpentdfConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.network_id


class GetOpentdfConfigRequest(TypedDict, closed=True):
    network_id: "capo_wickr.types.network_id.NetworkId"
    """<p>The ID of the Wickr network for which OpenTDF integration will be retrieved.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetOpentdfConfigRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetOpentdfConfigRequest:
    out: GetOpentdfConfigRequest = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    else:
        out["network_id"] = ""
    return out
