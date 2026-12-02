"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSnapmirrorRelationshipResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship


class CreateSnapmirrorRelationshipResponse(TypedDict, closed=True):
    snapmirror_relationship: NotRequired[
        "capo_fsx.types.snapmirror_relationship.SnapmirrorRelationship"
    ]
    """<p>A description of the SnapMirror relationship.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateSnapmirrorRelationshipResponse) -> dict:
    out: dict = {}
    if "snapmirror_relationship" in value:
        import capo_fsx.types.snapmirror_relationship

        out["SnapmirrorRelationship"] = (
            capo_fsx.types.snapmirror_relationship.serialize_aws_json_1_1(
                value["snapmirror_relationship"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateSnapmirrorRelationshipResponse:
    out: CreateSnapmirrorRelationshipResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorRelationship") is not None:
        import capo_fsx.types.snapmirror_relationship

        out["snapmirror_relationship"] = (
            capo_fsx.types.snapmirror_relationship.deserialize_aws_json_1_1(
                data["SnapmirrorRelationship"]
            )
        )
    return out
