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
def serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_backup_external.types.aws_tag_map

    out["Tags"] = capo_backup_external.types.aws_tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> TagResourceInput:
    out: TagResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("Tags") is not None:
        import capo_backup_external.types.aws_tag_map

        out["tags"] = capo_backup_external.types.aws_tag_map.deserialize_json(
            data["Tags"]
        )
    else:
        out["tags"] = {}
    return out
