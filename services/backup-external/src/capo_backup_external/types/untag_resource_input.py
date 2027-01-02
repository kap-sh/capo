"""Generated from Smithy shape ``com.amazonaws.backupexternal#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.tag_key_list
    import capo_backup_external.types.taggable_resource_arn


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_backup_external.types.taggable_resource_arn.TaggableResourceArn"
    """The Amazon Resource Name (ARN) of the resource."""
    tag_keys: "capo_backup_external.types.tag_key_list.TagKeyList"
    """The keys of the tags to remove from the resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    import capo_backup_external.types.tag_key_list

    out["TagKeys"] = capo_backup_external.types.tag_key_list._serialize_json(
        value["tag_keys"]
    )
    return out
