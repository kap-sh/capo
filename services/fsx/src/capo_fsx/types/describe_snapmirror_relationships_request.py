"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapmirrorRelationshipsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token
    import capo_fsx.types.snapmirror_relationship_filters
    import capo_fsx.types.snapmirror_relationship_ids


class DescribeSnapmirrorRelationshipsRequest(TypedDict, closed=True):
    snapmirror_relationship_ids: NotRequired[
        "capo_fsx.types.snapmirror_relationship_ids.SnapmirrorRelationshipIds"
    ]
    """<p>The IDs of the SnapMirror relationships that you want to retrieve. If you also specify <code>Filters</code>, only SnapMirror relationships that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a <code>SnapmirrorRelationshipNotFound</code> error occurs.</p>"""
    filters: NotRequired[
        "capo_fsx.types.snapmirror_relationship_filters.SnapmirrorRelationshipFilters"
    ]
    """<p>The filters structure. The supported names are <code>file-system-id</code> or <code>destination-volume-id</code>.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeSnapmirrorRelationshipsRequest) -> dict:
    out: dict = {}
    if "snapmirror_relationship_ids" in value:
        import capo_fsx.types.snapmirror_relationship_ids

        out["SnapmirrorRelationshipIds"] = (
            capo_fsx.types.snapmirror_relationship_ids.serialize_aws_json_1_1(
                value["snapmirror_relationship_ids"]
            )
        )
    if "filters" in value:
        import capo_fsx.types.snapmirror_relationship_filters

        out["Filters"] = (
            capo_fsx.types.snapmirror_relationship_filters.serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeSnapmirrorRelationshipsRequest:
    out: DescribeSnapmirrorRelationshipsRequest = {}  # type: ignore[typeddict-item]
    if data.get("SnapmirrorRelationshipIds") is not None:
        import capo_fsx.types.snapmirror_relationship_ids

        out["snapmirror_relationship_ids"] = (
            capo_fsx.types.snapmirror_relationship_ids.deserialize_aws_json_1_1(
                data["SnapmirrorRelationshipIds"]
            )
        )
    if data.get("Filters") is not None:
        import capo_fsx.types.snapmirror_relationship_filters

        out["filters"] = (
            capo_fsx.types.snapmirror_relationship_filters.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
