"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateVersionSet``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_version

LaunchTemplateVersionSet: TypeAlias = list[
    "capo_ec2.types.launch_template_version.LaunchTemplateVersion"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateVersionSet:
    import capo_ec2.types.launch_template_version

    out: LaunchTemplateVersionSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.launch_template_version._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> LaunchTemplateVersionSet:
    import capo_ec2.types.launch_template_version

    out: LaunchTemplateVersionSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.launch_template_version._deserialize_ec2_query(child))
    return out


def _redact_sensitive(value: LaunchTemplateVersionSet) -> list[Any]:
    import capo_ec2.types.launch_template_version

    return [
        capo_ec2.types.launch_template_version._redact_sensitive(item) for item in value
    ]
