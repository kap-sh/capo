"""Generated from Smithy shape ``com.amazonaws.networkmanager#DeletePeeringRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.peering_id


class DeletePeeringRequest(TypedDict, closed=True):
    peering_id: "capo_networkmanager.types.peering_id.PeeringId"
    """<p>The ID of the peering connection to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletePeeringRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeletePeeringRequest:
    out: DeletePeeringRequest = {}  # type: ignore[typeddict-item]
    if data.get("PeeringId") is not None:
        out["peering_id"] = data["PeeringId"]
    else:
        out["peering_id"] = ""
    return out
