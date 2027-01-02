"""Generated from Smithy shape ``com.amazonaws.s3control#RegionalBucketList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.regional_bucket

RegionalBucketList: TypeAlias = list[
    "capo_s3_control.types.regional_bucket.RegionalBucket"
]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> RegionalBucketList:
    import capo_s3_control.types.regional_bucket

    out: RegionalBucketList = []
    for child in el.findall("RegionalBucket"):
        out.append(capo_s3_control.types.regional_bucket._deserialize_xml(child))
    return out


def _deserialize_xml_flat(parent: Element, tag: str) -> RegionalBucketList:
    import capo_s3_control.types.regional_bucket

    out: RegionalBucketList = []
    for child in parent.findall(tag):
        out.append(capo_s3_control.types.regional_bucket._deserialize_xml(child))
    return out
