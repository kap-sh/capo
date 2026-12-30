"""Generated from Smithy shape ``com.amazonaws.s3control#NetworkOrigin``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element

NetworkOrigin: TypeAlias = Literal[
    "Internet",
    "VPC",
]


# --- restXml ser/de ---
def from_xml_text(text: str) -> NetworkOrigin:
    return cast(NetworkOrigin, text)


def deserialize_xml(el: Element) -> NetworkOrigin:
    return from_xml_text(el.text or "")
