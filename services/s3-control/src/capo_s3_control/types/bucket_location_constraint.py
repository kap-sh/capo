"""Generated from Smithy shape ``com.amazonaws.s3control#BucketLocationConstraint``."""

from typing import Literal, TypeAlias

from capo_s3_control._protocol.xml import Element, SubElement

BucketLocationConstraint: TypeAlias = Literal[
    "EU",
    "eu-west-1",
    "us-west-1",
    "us-west-2",
    "ap-south-1",
    "ap-southeast-1",
    "ap-southeast-2",
    "ap-northeast-1",
    "sa-east-1",
    "cn-north-1",
    "eu-central-1",
]


# --- restXml ser/de ---
def _to_xml_text(value: BucketLocationConstraint) -> str:
    return value


def _serialize_xml(value: BucketLocationConstraint, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
