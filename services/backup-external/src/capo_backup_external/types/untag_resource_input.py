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
def serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    import capo_backup_external.types.tag_key_list

    out["TagKeys"] = capo_backup_external.types.tag_key_list.serialize_json(
        value["tag_keys"]
    )
    return out


def deserialize_json(data: dict) -> UntagResourceInput:
    out: UntagResourceInput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("TagKeys") is not None:
        import capo_backup_external.types.tag_key_list

        out["tag_keys"] = capo_backup_external.types.tag_key_list.deserialize_json(
            data["TagKeys"]
        )
    else:
        out["tag_keys"] = []
    return out
