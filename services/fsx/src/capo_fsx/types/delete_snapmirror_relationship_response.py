"""Generated from Smithy shape ``com.amazonaws.fsx#DeleteSnapmirrorRelationshipResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship_id
    import capo_fsx.types.snapmirror_relationship_lifecycle


class DeleteSnapmirrorRelationshipResponse(TypedDict, closed=True):
    snapmirror_relationship_id: NotRequired[
        "capo_fsx.types.snapmirror_relationship_id.SnapmirrorRelationshipId"
    ]
    """<p>The ID of the SnapMirror relationship that's being deleted.</p>"""
    lifecycle: NotRequired[
        "capo_fsx.types.snapmirror_relationship_lifecycle.SnapmirrorRelationshipLifecycle"
    ]
    """<p>The lifecycle state of the SnapMirror relationship being deleted. If the <code>DeleteSnapmirrorRelationship</code> operation is successful, this value is <code>DELETING</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteSnapmirrorRelationshipResponse) -> dict:
    out: dict = {}
    if "snapmirror_relationship_id" in value:
        out["SnapmirrorRelationshipId"] = value["snapmirror_relationship_id"]
    if "lifecycle" in value:
        import capo_fsx.types.snapmirror_relationship_lifecycle

        out["Lifecycle"] = (
            capo_fsx.types.snapmirror_relationship_lifecycle.serialize_aws_json_1_1(
                value["lifecycle"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteSnapmirrorRelationshipResponse:
    out: DeleteSnapmirrorRelationshipResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorRelationshipId") is not None:
        out["snapmirror_relationship_id"] = data["SnapmirrorRelationshipId"]
    if data.get("Lifecycle") is not None:
        import capo_fsx.types.snapmirror_relationship_lifecycle

        out["lifecycle"] = (
            capo_fsx.types.snapmirror_relationship_lifecycle.deserialize_aws_json_1_1(
                data["Lifecycle"]
            )
        )
    return out
