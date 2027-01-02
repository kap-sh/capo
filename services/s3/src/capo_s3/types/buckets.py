"""Generated from Smithy shape ``com.amazonaws.s3#Buckets``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.bucket

Buckets: TypeAlias = list["capo_s3.types.bucket.Bucket"]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> Buckets:
    import capo_s3.types.bucket

    out: Buckets = []
    for child in el.findall("Bucket"):
        out.append(capo_s3.types.bucket._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> Buckets:
    import capo_s3.types.bucket

    out: Buckets = []
    for child in parent.findall(tag):
        out.append(capo_s3.types.bucket._deserialize_xml(child))
    return out
