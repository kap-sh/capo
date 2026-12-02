"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapmirrorRelationshipsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.next_token
    import capo_fsx.types.snapmirror_relationships


class DescribeSnapmirrorRelationshipsResponse(TypedDict, closed=True):
    snapmirror_relationships: NotRequired[
        "capo_fsx.types.snapmirror_relationships.SnapmirrorRelationships"
    ]
    """<p>Describes each SnapMirror relationship returned by the <code>DescribeSnapmirrorRelationships</code> operation.</p>"""
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeSnapmirrorRelationshipsResponse) -> dict:
    out: dict = {}
    if "snapmirror_relationships" in value:
        import capo_fsx.types.snapmirror_relationships

        out["SnapmirrorRelationships"] = (
            capo_fsx.types.snapmirror_relationships.serialize_aws_json_1_1(
                value["snapmirror_relationships"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeSnapmirrorRelationshipsResponse:
    out: DescribeSnapmirrorRelationshipsResponse = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorRelationships") is not None:
        import capo_fsx.types.snapmirror_relationships

        out["snapmirror_relationships"] = (
            capo_fsx.types.snapmirror_relationships.deserialize_aws_json_1_1(
                data["SnapmirrorRelationships"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
