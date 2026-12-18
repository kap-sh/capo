"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.taggable_resource_arn


class ListTagsInput(TypedDict, closed=True):
    resource_arn: "capo_backup_external.types.taggable_resource_arn.TaggableResourceArn"
    """The Amazon Resource Name (ARN) of the resource."""


# --- restJson1 ser/de ---
def serialize_json(value: ListTagsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListTagsInput:
    out: ListTagsInput = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    return out
