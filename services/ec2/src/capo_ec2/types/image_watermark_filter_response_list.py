"""Generated from Smithy shape ``com.amazonaws.ec2#ImageWatermarkFilterResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_watermark_filter_response

ImageWatermarkFilterResponseList: TypeAlias = list[
    "capo_ec2.types.image_watermark_filter_response.ImageWatermarkFilterResponse"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImageWatermarkFilterResponseList:
    import capo_ec2.types.image_watermark_filter_response

    out: ImageWatermarkFilterResponseList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.image_watermark_filter_response._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ImageWatermarkFilterResponseList:
    import capo_ec2.types.image_watermark_filter_response

    out: ImageWatermarkFilterResponseList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.image_watermark_filter_response._deserialize_ec2_query(child)
        )
    return out
