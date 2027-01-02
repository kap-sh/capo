"""Generated from Smithy shape ``com.amazonaws.s3#ArchiveStatus``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element

ArchiveStatus: TypeAlias = Literal[
    "ARCHIVE_ACCESS",
    "DEEP_ARCHIVE_ACCESS",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> ArchiveStatus:
    return cast(ArchiveStatus, text)


def _deserialize_xml(el: Element) -> ArchiveStatus:
    return _from_xml_text(el.text or "")
