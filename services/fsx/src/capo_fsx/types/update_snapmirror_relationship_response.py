"""Generated from Smithy shape ``com.amazonaws.fsx#UpdateSnapmirrorRelationshipResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_relationship


class UpdateSnapmirrorRelationshipResponse(TypedDict, closed=True):
    snapmirror_relationship: NotRequired[
        "capo_fsx.types.snapmirror_relationship.SnapmirrorRelationship"
    ]
    """<p>A description of the SnapMirror relationship that was just updated.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSnapmirrorRelationshipResponse) -> dict:
    out: dict = {}
    if "snapmirror_relationship" in value:
        import capo_fsx.types.snapmirror_relationship

        out["SnapmirrorRelationship"] = (
            capo_fsx.types.snapmirror_relationship.serialize_aws_json_1_1(
                value["snapmirror_relationship"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSnapmirrorRelationshipResponse:
    out: UpdateSnapmirrorRelationshipResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorRelationship") is not None:
        import capo_fsx.types.snapmirror_relationship

        out["snapmirror_relationship"] = (
            capo_fsx.types.snapmirror_relationship.deserialize_aws_json_1_1(
                data["SnapmirrorRelationship"]
            )
        )
    return out
