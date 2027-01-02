"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListInvalidationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.invalidation_list


class ListInvalidationsResult(TypedDict, closed=True):
    invalidation_list: NotRequired[
        "capo_cloudfront.types.invalidation_list.InvalidationList"
    ]
    """<p>Information about invalidation batches.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListInvalidationsResult:
    out: ListInvalidationsResult = {}  # type: ignore[typeddict-item]
    child_invalidation_list = el.find("InvalidationList")
    if child_invalidation_list is not None:
        import capo_cloudfront.types.invalidation_list

        out["invalidation_list"] = (
            capo_cloudfront.types.invalidation_list._deserialize_xml(
                child_invalidation_list
            )
        )
    return out
