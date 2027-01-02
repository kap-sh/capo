"""Generated from Smithy shape ``com.amazonaws.s3control#ObjectLambdaAllowedFeature``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ObjectLambdaAllowedFeature: TypeAlias = Literal[
    "GetObject-Range",
    "GetObject-PartNumber",
    "HeadObject-Range",
    "HeadObject-PartNumber",
]


# --- restXml ser/de ---
def _to_xml_text(value: ObjectLambdaAllowedFeature) -> str:
    return value


def _from_xml_text(text: str) -> ObjectLambdaAllowedFeature:
    return cast(ObjectLambdaAllowedFeature, text)


def _serialize_xml(
    value: ObjectLambdaAllowedFeature, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ObjectLambdaAllowedFeature:
    return _from_xml_text(el.text or "")
