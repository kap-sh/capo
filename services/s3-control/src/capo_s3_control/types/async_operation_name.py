"""Generated from Smithy shape ``com.amazonaws.s3control#AsyncOperationName``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element

AsyncOperationName: TypeAlias = Literal[
    "CreateMultiRegionAccessPoint",
    "DeleteMultiRegionAccessPoint",
    "PutMultiRegionAccessPointPolicy",
]


# --- restXml ser/de ---
def _from_xml_text(text: str) -> AsyncOperationName:
    return cast(AsyncOperationName, text)


def _deserialize_xml(el: Element) -> AsyncOperationName:
    return _from_xml_text(el.text or "")
