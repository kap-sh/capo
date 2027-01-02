"""Generated from Smithy shape ``com.amazonaws.s3control#S3ChecksumAlgorithm``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

S3ChecksumAlgorithm: TypeAlias = Literal[
    "CRC32",
    "CRC32C",
    "SHA1",
    "SHA256",
    "CRC64NVME",
    "SHA512",
    "MD5",
    "XXHASH64",
    "XXHASH3",
    "XXHASH128",
]


# --- restXml ser/de ---
def _to_xml_text(value: S3ChecksumAlgorithm) -> str:
    return value


def _from_xml_text(text: str) -> S3ChecksumAlgorithm:
    return cast(S3ChecksumAlgorithm, text)


def _serialize_xml(value: S3ChecksumAlgorithm, parent: Element, tag: str) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> S3ChecksumAlgorithm:
    return _from_xml_text(el.text or "")
