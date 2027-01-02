"""Generated from Smithy shape ``com.amazonaws.s3control#ComputeObjectChecksumAlgorithm``."""

from typing import Literal, TypeAlias, cast

from capo_s3_control._protocol.xml import Element, SubElement

ComputeObjectChecksumAlgorithm: TypeAlias = Literal[
    "CRC32",
    "CRC32C",
    "CRC64NVME",
    "MD5",
    "SHA1",
    "SHA256",
    "SHA512",
    "XXHASH64",
    "XXHASH3",
    "XXHASH128",
]


# --- restXml ser/de ---
def _to_xml_text(value: ComputeObjectChecksumAlgorithm) -> str:
    return value


def _from_xml_text(text: str) -> ComputeObjectChecksumAlgorithm:
    return cast(ComputeObjectChecksumAlgorithm, text)


def _serialize_xml(
    value: ComputeObjectChecksumAlgorithm, parent: Element, tag: str
) -> None:
    SubElement(parent, tag).text = _to_xml_text(value)


def _deserialize_xml(el: Element) -> ComputeObjectChecksumAlgorithm:
    return _from_xml_text(el.text or "")
