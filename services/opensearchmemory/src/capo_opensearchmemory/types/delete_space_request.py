"""Generated from Smithy shape ``com.amazonaws.opensearchmemory#DeleteSpaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearchmemory.types.space_id


class DeleteSpaceRequest(TypedDict, closed=True):
    space_id: "capo_opensearchmemory.types.space_id.SpaceId"
    """<p>The ID of the space to delete.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteSpaceRequest) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    return out
