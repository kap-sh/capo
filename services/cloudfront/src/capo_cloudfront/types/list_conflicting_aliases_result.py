"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListConflictingAliasesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.conflicting_aliases_list


class ListConflictingAliasesResult(TypedDict, closed=True):
    conflicting_aliases_list: NotRequired[
        "capo_cloudfront.types.conflicting_aliases_list.ConflictingAliasesList"
    ]
    """<p>A list of conflicting aliases.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListConflictingAliasesResult:
    out: ListConflictingAliasesResult = {}  # type: ignore[typeddict-item]
    child_conflicting_aliases_list = el.find("ConflictingAliasesList")
    if child_conflicting_aliases_list is not None:
        import capo_cloudfront.types.conflicting_aliases_list

        out["conflicting_aliases_list"] = (
            capo_cloudfront.types.conflicting_aliases_list._deserialize_xml(
                child_conflicting_aliases_list
            )
        )
    return out
