"""Generated from Smithy shape ``com.amazonaws.connect#AssociateInstanceStorageConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.association_id


class AssociateInstanceStorageConfigResponse(TypedDict, closed=True):
    association_id: NotRequired["capo_connect.types.association_id.AssociationId"]
    """<p>The existing association identifier that uniquely identifies the resource type and storage config for the given instance ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateInstanceStorageConfigResponse:
    out: AssociateInstanceStorageConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociationId") is not None:
        out["association_id"] = data["AssociationId"]
    return out
