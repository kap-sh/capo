"""Generated from Smithy shape ``com.amazonaws.s3#Tagging``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.tag_set


class Tagging(TypedDict, closed=True):
    tag_set: "capo_s3.types.tag_set.TagSet"
    """<p>A collection for a set of tags</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: Tagging, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3.types.tag_set

    capo_s3.types.tag_set._serialize_xml(value["tag_set"], el, "TagSet")
