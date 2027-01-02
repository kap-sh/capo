"""Generated from Smithy shape ``com.amazonaws.s3#ObjectVersionStorageClass``."""

from typing import Literal, TypeAlias, cast

from capo_s3._protocol.xml import Element

ObjectVersionStorageClass: TypeAlias = Literal["STANDARD",]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> ObjectVersionStorageClass:
    return cast(ObjectVersionStorageClass, text)


def _deserialize_xml(el: Element) -> ObjectVersionStorageClass:
    return _from_xml_text(el.text or "")
