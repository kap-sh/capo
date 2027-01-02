"""Generated from Smithy shape ``com.amazonaws.neptune#TagListMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.tag_list


class TagListMessage(TypedDict, closed=True):
    tag_list: NotRequired["capo_neptune.types.tag_list.TagList"]
    """<p>List of tags returned by the ListTagsForResource operation.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TagListMessage:
    out: TagListMessage = {}  # type: ignore[typeddict-item]
    child_tag_list = el.find("TagList")
    if child_tag_list is not None:
        import capo_neptune.types.tag_list

        out["tag_list"] = capo_neptune.types.tag_list._deserialize_query(child_tag_list)
    return out
