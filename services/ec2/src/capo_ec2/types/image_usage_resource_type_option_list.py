"""Generated from Smithy shape ``com.amazonaws.ec2#ImageUsageResourceTypeOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.image_usage_resource_type_option

ImageUsageResourceTypeOptionList: TypeAlias = list[
    "capo_ec2.types.image_usage_resource_type_option.ImageUsageResourceTypeOption"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImageUsageResourceTypeOptionList:
    import capo_ec2.types.image_usage_resource_type_option

    out: ImageUsageResourceTypeOptionList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.image_usage_resource_type_option._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ImageUsageResourceTypeOptionList:
    import capo_ec2.types.image_usage_resource_type_option

    out: ImageUsageResourceTypeOptionList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.image_usage_resource_type_option._deserialize_ec2_query(
                child
            )
        )
    return out
