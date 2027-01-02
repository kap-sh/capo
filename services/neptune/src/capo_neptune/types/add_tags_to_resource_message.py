"""Generated from Smithy shape ``com.amazonaws.neptune#AddTagsToResourceMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.string
    import capo_neptune.types.tag_list


class AddTagsToResourceMessage(TypedDict, closed=True):
    resource_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The Amazon Neptune resource that the tags are added to. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see <a href="https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing"> Constructing an Amazon Resource Name (ARN)</a>.</p>"""
    tags: NotRequired["capo_neptune.types.tag_list.TagList"]
    """<p>The tags to be assigned to the Amazon Neptune resource.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddTagsToResourceMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_name" in value:
        pairs.append((f"{key_prefix}ResourceName", str(value["resource_name"])))
    if "tags" in value:
        import capo_neptune.types.tag_list

        capo_neptune.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
