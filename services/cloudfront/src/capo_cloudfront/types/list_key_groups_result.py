"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListKeyGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.key_group_list


class ListKeyGroupsResult(TypedDict, closed=True):
    key_group_list: NotRequired["capo_cloudfront.types.key_group_list.KeyGroupList"]
    """<p>A list of key groups.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListKeyGroupsResult:
    out: ListKeyGroupsResult = {}  # type: ignore[typeddict-item]
    child_key_group_list = el.find("KeyGroupList")
    if child_key_group_list is not None:
        import capo_cloudfront.types.key_group_list

        out["key_group_list"] = capo_cloudfront.types.key_group_list._deserialize_xml(
            child_key_group_list
        )
    return out
