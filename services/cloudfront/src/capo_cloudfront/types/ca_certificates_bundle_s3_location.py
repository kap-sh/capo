"""Generated from Smithy shape ``com.amazonaws.cloudfront#CaCertificatesBundleS3Location``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class CaCertificatesBundleS3Location(TypedDict, closed=True):
    bucket: "capo_cloudfront.types.string.string"
    """<p>The S3 bucket.</p>"""
    key: "capo_cloudfront.types.string.string"
    """<p>The location's key.</p>"""
    region: "capo_cloudfront.types.string.string"
    """<p>The location's Region.</p>"""
    version: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The location's version.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CaCertificatesBundleS3Location, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Bucket").text = str(value["bucket"])
    SubElement(el, "Key").text = str(value["key"])
    SubElement(el, "Region").text = str(value["region"])
    if "version" in value:
        SubElement(el, "Version").text = str(value["version"])
