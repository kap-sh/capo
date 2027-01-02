"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteSnapmirrorRelationshipRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.client_request_token
    import capo_fsx.types.snapmirror_relationship_id


class DeleteSnapmirrorRelationshipRequest(TypedDict, closed=True):
    client_request_token: NotRequired[
        "capo_fsx.types.client_request_token.ClientRequestToken"
    ]
    snapmirror_relationship_id: NotRequired[
        "capo_fsx.types.snapmirror_relationship_id.SnapmirrorRelationshipId"
    ]
    """<p>The ID of the SnapMirror relationship that you are deleting.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteSnapmirrorRelationshipRequest) -> dict:
    out: dict = {}
    if "client_request_token" in value:
        out["ClientRequestToken"] = value["client_request_token"]
    if "snapmirror_relationship_id" in value:
        out["SnapmirrorRelationshipId"] = value["snapmirror_relationship_id"]
    return out
