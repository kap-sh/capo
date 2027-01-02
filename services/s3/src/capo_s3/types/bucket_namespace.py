"""Generated from Smithy shape ``com.amazonaws.s3#BucketNamespace``."""

from typing import Literal, TypeAlias

from capo_s3._protocol.xml import Element, SubElement

BucketNamespace: TypeAlias = Literal[
    "account-regional",
    "global",
]


# --- restXml ser/de ---
def _to_xml_text(value: BucketNamespace) -> str:
    return value


def _serialize_xml(value: BucketNamespace, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)
