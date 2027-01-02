"""Generated from Smithy shape ``com.amazonaws.cloudfront#GetFieldLevelEncryptionProfileConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class GetFieldLevelEncryptionProfileConfigRequest(TypedDict, closed=True):
    id: "capo_cloudfront.types.string.string"
    """<p>Get the ID for the field-level encryption profile configuration information.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: GetFieldLevelEncryptionProfileConfigRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
