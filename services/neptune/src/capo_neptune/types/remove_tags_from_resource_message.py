"""Generated from Smithy shape ``com.amazonaws.neptune#RemoveTagsFromResourceMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune.types.key_list
    import capo_neptune.types.string


class RemoveTagsFromResourceMessage(TypedDict, closed=True):
    resource_name: NotRequired["capo_neptune.types.string.String"]
    """<p>The Amazon Neptune resource that the tags are removed from. This value is an Amazon Resource Name (ARN). For information about creating an ARN, see <a href="https://docs.aws.amazon.com/neptune/latest/UserGuide/tagging.ARN.html#tagging.ARN.Constructing"> Constructing an Amazon Resource Name (ARN)</a>.</p>"""
    tag_keys: NotRequired["capo_neptune.types.key_list.KeyList"]
    """<p>The tag key (name) of the tag to be removed.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveTagsFromResourceMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_name" in value:
        pairs.append((f"{key_prefix}ResourceName", str(value["resource_name"])))
    if "tag_keys" in value:
        import capo_neptune.types.key_list

        capo_neptune.types.key_list._serialize_query(
            value["tag_keys"], pairs, f"{key_prefix}TagKeys"
        )
