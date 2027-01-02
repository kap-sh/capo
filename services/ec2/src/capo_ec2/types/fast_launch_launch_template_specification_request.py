"""Generated from Smithy shape ``com.amazonaws.ec2#FastLaunchLaunchTemplateSpecificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_id
    import capo_ec2.types.string


class FastLaunchLaunchTemplateSpecificationRequest(TypedDict, closed=True):
    launch_template_id: NotRequired[
        "capo_ec2.types.launch_template_id.LaunchTemplateId"
    ]
    """<p>Specify the ID of the launch template that the AMI should use for Windows fast launch.</p>"""
    launch_template_name: NotRequired["capo_ec2.types.string.String"]
    """<p>Specify the name of the launch template that the AMI should use for Windows fast launch.</p>"""
    version: NotRequired["capo_ec2.types.string.String"]
    """<p>Specify the version of the launch template that the AMI should use for Windows fast launch.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FastLaunchLaunchTemplateSpecificationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "launch_template_id" in value:
        pairs.append(
            (f"{key_prefix}LaunchTemplateId", str(value["launch_template_id"]))
        )
    if "launch_template_name" in value:
        pairs.append(
            (f"{key_prefix}LaunchTemplateName", str(value["launch_template_name"]))
        )
    if "version" in value:
        pairs.append((f"{key_prefix}Version", str(value["version"])))
