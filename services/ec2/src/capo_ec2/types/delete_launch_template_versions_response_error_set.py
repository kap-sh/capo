"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLaunchTemplateVersionsResponseErrorSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.delete_launch_template_versions_response_error_item

DeleteLaunchTemplateVersionsResponseErrorSet: TypeAlias = list[
    "capo_ec2.types.delete_launch_template_versions_response_error_item.DeleteLaunchTemplateVersionsResponseErrorItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteLaunchTemplateVersionsResponseErrorSet:
    import capo_ec2.types.delete_launch_template_versions_response_error_item

    out: DeleteLaunchTemplateVersionsResponseErrorSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.delete_launch_template_versions_response_error_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> DeleteLaunchTemplateVersionsResponseErrorSet:
    import capo_ec2.types.delete_launch_template_versions_response_error_item

    out: DeleteLaunchTemplateVersionsResponseErrorSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.delete_launch_template_versions_response_error_item._deserialize_ec2_query(
                child
            )
        )
    return out
