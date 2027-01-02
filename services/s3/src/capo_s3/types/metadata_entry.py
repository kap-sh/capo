"""Generated from Smithy shape ``com.amazonaws.s3#MetadataEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3.types.metadata_key
    import capo_s3.types.metadata_value


class MetadataEntry(TypedDict, closed=True):
    name: NotRequired["capo_s3.types.metadata_key.MetadataKey"]
    """<p>Name of the object.</p>"""
    value: NotRequired["capo_s3.types.metadata_value.MetadataValue"]
    """<p>Value of the object.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: MetadataEntry, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "name" in value:
        SubElement(el, "Name").text = str(value["name"])
    if "value" in value:
        SubElement(el, "Value").text = str(value["value"])
