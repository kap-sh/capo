"""Generated from Smithy shape ``com.amazonaws.s3control#S3ObjectLockRetentionMode``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

S3ObjectLockRetentionMode: TypeAlias = Literal[
    "COMPLIANCE",
    "GOVERNANCE",
]


# --- restXml ser/de ---
def _to_xml_text(value: S3ObjectLockRetentionMode) -> str:
    return value


def _from_xml_text(text: str) -> S3ObjectLockRetentionMode:
    return cast(S3ObjectLockRetentionMode, text)


def _serialize_xml(value: S3ObjectLockRetentionMode, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> S3ObjectLockRetentionMode:
    return _from_xml_text(el.text or "")
