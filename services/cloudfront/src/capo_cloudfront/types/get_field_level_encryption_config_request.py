"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetFieldLevelEncryptionConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetFieldLevelEncryptionConfigRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>Request the ID for the field-level encryption configuration information.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetFieldLevelEncryptionConfigRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
