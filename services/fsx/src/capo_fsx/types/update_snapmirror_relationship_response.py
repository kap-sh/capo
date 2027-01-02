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
def _deserialize_aws_json_1_1(data: dict) -> UpdateSnapmirrorRelationshipResponse:
    out: UpdateSnapmirrorRelationshipResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorRelationship") is not None:
        import capo_fsx.types.snapmirror_relationship

        out["snapmirror_relationship"] = (
            capo_fsx.types.snapmirror_relationship._deserialize_aws_json_1_1(
                data["SnapmirrorRelationship"]
            )
        )
    return out
