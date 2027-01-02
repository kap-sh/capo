"""Generated from Smithy shape ``com.amazonaws.backupexternal#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.aws_tag_map
    import capo_backup_external.types.taggable_resource_arn


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_backup_external.types.taggable_resource_arn.TaggableResourceArn"
    """The Amazon Resource Name (ARN) of the resource."""
    tags: "capo_backup_external.types.aws_tag_map.AwsTagMap"
    """The tags to add or update on the resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_backup_external.types.aws_tag_map

    out["Tags"] = capo_backup_external.types.aws_tag_map._serialize_json(value["tags"])
    return out
