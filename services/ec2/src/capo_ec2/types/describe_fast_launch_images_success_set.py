"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeFastLaunchImagesSuccessSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.describe_fast_launch_images_success_item

DescribeFastLaunchImagesSuccessSet: TypeAlias = list[
    "capo_ec2.types.describe_fast_launch_images_success_item.DescribeFastLaunchImagesSuccessItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeFastLaunchImagesSuccessSet:
    import capo_ec2.types.describe_fast_launch_images_success_item

    out: DescribeFastLaunchImagesSuccessSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.describe_fast_launch_images_success_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> DescribeFastLaunchImagesSuccessSet:
    import capo_ec2.types.describe_fast_launch_images_success_item

    out: DescribeFastLaunchImagesSuccessSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.describe_fast_launch_images_success_item._deserialize_ec2_query(
                child
            )
        )
    return out
