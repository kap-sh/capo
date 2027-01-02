"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListConnectionFunctionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.connection_function_summary_list
    import capo_cloudfront.types.string


class ListConnectionFunctionsResult(TypedDict, closed=True):
    next_marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Indicates the next page of connection functions. To get the next page of the list, use this value in the <code>Marker</code> field of your request.</p>"""
    connection_functions: NotRequired[
        "capo_cloudfront.types.connection_function_summary_list.ConnectionFunctionSummaryList"
    ]
    """<p>A list of connection functions.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListConnectionFunctionsResult:
    out: ListConnectionFunctionsResult = {}  # type: ignore[typeddict-item]
    child_next_marker = el.find("NextMarker")
    if child_next_marker is not None:
        out["next_marker"] = str(child_next_marker.text or "")
    child_connection_functions = el.find("ConnectionFunctions")
    if child_connection_functions is not None:
        import capo_cloudfront.types.connection_function_summary_list

        out["connection_functions"] = (
            capo_cloudfront.types.connection_function_summary_list._deserialize_xml(
                child_connection_functions
            )
        )
    return out
