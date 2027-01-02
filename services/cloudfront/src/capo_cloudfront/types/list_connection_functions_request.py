"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListConnectionFunctionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.function_stage
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListConnectionFunctionsRequest(TypedDict, closed=True):
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Use this field when paginating results to indicate where to begin in your list. The response includes items in the list that occur after the marker. To get the next page of the list, set this field's value to the value of <code>NextMarker</code> from the current page's response.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of connection functions that you want returned in the response.</p>"""
    stage: NotRequired["capo_cloudfront.types.function_stage.FunctionStage"]
    """<p>The connection function's stage.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListConnectionFunctionsRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "marker" in value:
        SubElement(el, "Marker").text = str(value["marker"])
    if "max_items" in value:
        SubElement(el, "MaxItems").text = str(value["max_items"])
    if "stage" in value:
        import capo_cloudfront.types.function_stage

        capo_cloudfront.types.function_stage._serialize_xml(value["stage"], el, "Stage")
