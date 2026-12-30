"""Generated from Smithy shape ``com.amazonaws.s3control#MultiRegionAccessPointStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element

MultiRegionAccessPointStatus: TypeAlias = Literal[
    "READY",
    "INCONSISTENT_ACROSS_REGIONS",
    "CREATING",
    "PARTIALLY_CREATED",
    "PARTIALLY_DELETED",
    "DELETING",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> MultiRegionAccessPointStatus:
    return cast(MultiRegionAccessPointStatus, text)


def deserialize_xml(el: Element) -> MultiRegionAccessPointStatus:
    return from_xml_text(el.text or "")
