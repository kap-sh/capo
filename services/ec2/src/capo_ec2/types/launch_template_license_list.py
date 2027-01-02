"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateLicenseList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_license_configuration

LaunchTemplateLicenseList: TypeAlias = list[
    "capo_ec2.types.launch_template_license_configuration.LaunchTemplateLicenseConfiguration"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateLicenseList:
    import capo_ec2.types.launch_template_license_configuration

    out: LaunchTemplateLicenseList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.launch_template_license_configuration._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> LaunchTemplateLicenseList:
    import capo_ec2.types.launch_template_license_configuration

    out: LaunchTemplateLicenseList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.launch_template_license_configuration._deserialize_ec2_query(
                child
            )
        )
    return out
