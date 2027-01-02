"""Generated from Smithy shape ``com.amazonaws.s3control#Tagging``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.s3_tag_set


class Tagging(TypedDict, closed=True):
    tag_set: "capo_s3_control.types.s3_tag_set.S3TagSet"
    """<p>A collection for a set of tags.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: Tagging, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_s3_control.types.s3_tag_set

    capo_s3_control.types.s3_tag_set._serialize_xml(value["tag_set"], el, "TagSet")
