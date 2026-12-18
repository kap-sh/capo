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
def serialize_xml(
    value: GetFieldLevelEncryptionConfigRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> GetFieldLevelEncryptionConfigRequest:
    out: GetFieldLevelEncryptionConfigRequest = {}  # type: ignore[typeddict-item]
    child_id = el.find("Id")
    if child_id is not None:
        out["id"] = str(child_id.text or "")
    else:
        out["id"] = ""
    return out
