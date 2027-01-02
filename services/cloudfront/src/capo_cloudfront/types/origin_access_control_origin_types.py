"""Generated from Smithy shape ``com.amazonaws.cloudfront#OriginAccessControlOriginTypes``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

OriginAccessControlOriginTypes: TypeAlias = Literal[
    "s3",
    "mediastore",
    "mediapackagev2",
    "lambda",
]


# --- restXml ser/de ---
def _to_xml_text(value: OriginAccessControlOriginTypes) -> str:
    return value


def _from_xml_text(text: str) -> OriginAccessControlOriginTypes:
    return cast(OriginAccessControlOriginTypes, text)


def _serialize_xml(
    value: OriginAccessControlOriginTypes, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> OriginAccessControlOriginTypes:
    return _from_xml_text(el.text or "")
