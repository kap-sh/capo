"""Generated from Smithy shape ``com.amazonaws.s3#ChecksumAlgorithmList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.checksum_algorithm

ChecksumAlgorithmList: TypeAlias = list[
    "capo_s3.types.checksum_algorithm.ChecksumAlgorithm"
]


# --- restXml ser/de ---
def deserialize_xml(el: Element) -> ChecksumAlgorithmList:
    import capo_s3.types.checksum_algorithm

    out: ChecksumAlgorithmList = []
    for child in el.findall("member"):
        out.append(capo_s3.types.checksum_algorithm.deserialize_xml(child))
    return out


def deserialize_xml_flat(parent: Element, tag: str) -> ChecksumAlgorithmList:
    import capo_s3.types.checksum_algorithm

    out: ChecksumAlgorithmList = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.checksum_algorithm.deserialize_xml(child))
    return out
