"""Generated from Smithy shape ``com.amazonaws.cloudfront#ContinuousDeploymentPolicyType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudfront._protocol.xml import Element, SubElement

ContinuousDeploymentPolicyType: TypeAlias = Literal[
    "SingleWeight",
    "SingleHeader",
]


# --- restXml ser/de ---
def _to_xml_text(value: ContinuousDeploymentPolicyType) -> str:
    return value


def _from_xml_text(text: str) -> ContinuousDeploymentPolicyType:
    return cast(ContinuousDeploymentPolicyType, text)


def _serialize_xml(
    value: ContinuousDeploymentPolicyType, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ContinuousDeploymentPolicyType:
    return _from_xml_text(el.text or "")
