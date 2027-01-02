"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#CreateAssetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.tags


class CreateAssetRequest(TypedDict, closed=True):
    id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The unique identifier for the Asset."""
    packaging_group_id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The ID of the PackagingGroup for the Asset."""
    resource_id: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The resource ID to include in SPEKE key requests."""
    source_arn: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """ARN of the source object in S3."""
    source_role_arn: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """The IAM role ARN used to access the source S3 bucket."""
    tags: NotRequired["capo_mediapackage_vod.types.tags.Tags"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAssetRequest) -> dict:
    out: dict = {}
    if "id" in value:
        out["id"] = value["id"]
    if "packaging_group_id" in value:
        out["packagingGroupId"] = value["packaging_group_id"]
    if "resource_id" in value:
        out["resourceId"] = value["resource_id"]
    if "source_arn" in value:
        out["sourceArn"] = value["source_arn"]
    if "source_role_arn" in value:
        out["sourceRoleArn"] = value["source_role_arn"]
    if "tags" in value:
        import capo_mediapackage_vod.types.tags

        out["tags"] = capo_mediapackage_vod.types.tags._serialize_json(value["tags"])
    return out
