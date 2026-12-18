"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeleteIntegrationConnectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.connection_id


class DeleteIntegrationConnectionRequest(TypedDict, closed=True):
    connection_id: "capo_amplifygen3.types.connection_id.ConnectionId"
    """<p>The ID of the integration connection.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIntegrationConnectionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteIntegrationConnectionRequest:
    out: DeleteIntegrationConnectionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionId") is not None:
        out["connection_id"] = data["ConnectionId"]
    else:
        out["connection_id"] = ""
    return out
