"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#DescribePackagingGroupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__integer
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.authorization
    import capo_mediapackage_vod.types.egress_access_logs
    import capo_mediapackage_vod.types.tags


class DescribePackagingGroupResponse(TypedDict, closed=True):
    approximate_asset_count: NotRequired[
        "capo_mediapackage_vod.types.__integer.__integer"
    ]
    """The approximate asset count of the PackagingGroup."""
    arn: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The ARN of the PackagingGroup."""
    authorization: NotRequired[
        "capo_mediapackage_vod.types.authorization.Authorization"
    ]
    created_at: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The time the PackagingGroup was created."""
    domain_name: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The fully qualified domain name for Assets in the PackagingGroup."""
    egress_access_logs: NotRequired[
        "capo_mediapackage_vod.types.egress_access_logs.EgressAccessLogs"
    ]
    id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The ID of the PackagingGroup."""
    tags: NotRequired["capo_mediapackage_vod.types.tags.Tags"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribePackagingGroupResponse:
    out: DescribePackagingGroupResponse = {}  # type: ignore[typeddict-item]
    if data.get("approximateAssetCount") is not None:
        out["approximate_asset_count"] = data["approximateAssetCount"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("authorization") is not None:
        import capo_mediapackage_vod.types.authorization

        out["authorization"] = (
            capo_mediapackage_vod.types.authorization._deserialize_json(
                data["authorization"]
            )
        )
    if data.get("createdAt") is not None:
        out["created_at"] = data["createdAt"]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("egressAccessLogs") is not None:
        import capo_mediapackage_vod.types.egress_access_logs

        out["egress_access_logs"] = (
            capo_mediapackage_vod.types.egress_access_logs._deserialize_json(
                data["egressAccessLogs"]
            )
        )
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("tags") is not None:
        import capo_mediapackage_vod.types.tags

        out["tags"] = capo_mediapackage_vod.types.tags._deserialize_json(data["tags"])
    return out
