"""Generated from Smithy shape ``com.amazonaws.cloudfront#ImportSource``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.import_source_type
    import capo_cloudfront.types.string


class ImportSource(TypedDict, closed=True):
    source_type: "capo_cloudfront.types.import_source_type.ImportSourceType"
    """<p>The source type of the import source for the key value store.</p>"""
    source_arn: "capo_cloudfront.types.string.string"
    """<p>The Amazon Resource Name (ARN) of the import source for the key value store.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: ImportSource, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    import capo_cloudfront.types.import_source_type

    capo_cloudfront.types.import_source_type._serialize_xml(
        value["source_type"], el, "SourceType"
    )
    SubElement(el, "SourceARN").text = str(value["source_arn"])
