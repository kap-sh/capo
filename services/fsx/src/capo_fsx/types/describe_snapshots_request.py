"""Generated from Smithy shape ``com.amazonaws.fsx#DescribeSnapshotsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.include_shared
    import capo_fsx.types.max_results
    import capo_fsx.types.next_token
    import capo_fsx.types.snapshot_filters
    import capo_fsx.types.snapshot_ids


class DescribeSnapshotsRequest(TypedDict, closed=True):
    snapshot_ids: NotRequired["capo_fsx.types.snapshot_ids.SnapshotIds"]
    """<p>The IDs of the snapshots that you want to retrieve. You can include snapshots of Amazon FSx for OpenZFS and Amazon FSx for NetApp ONTAP volumes in the same request. If you also specify <code>Filters</code>, only snapshots that match both the IDs and the filters are returned. If any IDs aren't found, or if a filter excludes any of them, a <code>SnapshotNotFound</code> error occurs.</p>"""
    filters: NotRequired["capo_fsx.types.snapshot_filters.SnapshotFilters"]
    """<p>The filters structure. The supported names are <code>file-system-id</code> or <code>volume-id</code>.</p>"""
    max_results: NotRequired["capo_fsx.types.max_results.MaxResults"]
    next_token: NotRequired["capo_fsx.types.next_token.NextToken"]
    include_shared: NotRequired["capo_fsx.types.include_shared.IncludeShared"]
    """<p>Set to <code>false</code> (default) if you want to only see the snapshots owned by your Amazon Web Services account. Set to <code>true</code> if you want to see the snapshots in your account and the ones shared with you from another account.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeSnapshotsRequest) -> dict:
    out: dict = {}
    if "snapshot_ids" in value:
        import capo_fsx.types.snapshot_ids

        out["SnapshotIds"] = capo_fsx.types.snapshot_ids.serialize_aws_json_1_1(
            value["snapshot_ids"]
        )
    if "filters" in value:
        import capo_fsx.types.snapshot_filters

        out["Filters"] = capo_fsx.types.snapshot_filters.serialize_aws_json_1_1(
            value["filters"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "include_shared" in value:
        out["IncludeShared"] = value["include_shared"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeSnapshotsRequest:
    out: DescribeSnapshotsRequest = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotIds") is not None:
        import capo_fsx.types.snapshot_ids

        out["snapshot_ids"] = capo_fsx.types.snapshot_ids.deserialize_aws_json_1_1(
            data["SnapshotIds"]
        )
    if data.get("Filters") is not None:
        import capo_fsx.types.snapshot_filters

        out["filters"] = capo_fsx.types.snapshot_filters.deserialize_aws_json_1_1(
            data["Filters"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("IncludeShared") is not None:
        out["include_shared"] = data["IncludeShared"]
    return out
