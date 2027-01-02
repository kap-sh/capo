"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListFunctionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.function_list


class ListFunctionsResult(TypedDict, closed=True):
    function_list: NotRequired["capo_cloudfront.types.function_list.FunctionList"]
    """<p>A list of CloudFront functions.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListFunctionsResult:
    out: ListFunctionsResult = {}  # type: ignore[typeddict-item]
    child_function_list = el.find("FunctionList")
    if child_function_list is not None:
        import capo_cloudfront.types.function_list

        out["function_list"] = capo_cloudfront.types.function_list._deserialize_xml(
            child_function_list
        )
    return out
