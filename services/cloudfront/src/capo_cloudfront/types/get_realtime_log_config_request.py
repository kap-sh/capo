"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetRealtimeLogConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetRealtimeLogConfigRequest(TypedDict, closed=True):
    name: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The name of the real-time log configuration to get.</p>"""
    arn: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The Amazon Resource Name (ARN) of the real-time log configuration to get.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetRealtimeLogConfigRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    if "name" in value:
        SubElement(el, "Name").text = str(value["name"])
    if "arn" in value:
        SubElement(el, "ARN").text = str(value["arn"])
