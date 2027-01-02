"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListTagsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.aws_tag_map


class ListTagsOutput(TypedDict, closed=True):
    tags: "capo_backup_external.types.aws_tag_map.AwsTagMap"
    """The tags associated with the resource."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsOutput:
    out: ListTagsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_backup_external.types.aws_tag_map

        out["tags"] = capo_backup_external.types.aws_tag_map._deserialize_json(
            data["Tags"]
        )
    else:
        out["tags"] = {}
    return out
