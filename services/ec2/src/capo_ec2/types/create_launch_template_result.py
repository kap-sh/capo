"""Generated from Smithy shape ``com.amazonaws.ec2#CreateLaunchTemplateResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template
    import capo_ec2.types.validation_warning


class CreateLaunchTemplateResult(TypedDict, closed=True):
    launch_template: NotRequired["capo_ec2.types.launch_template.LaunchTemplate"]
    """<p>Information about the launch template.</p>"""
    warning: NotRequired["capo_ec2.types.validation_warning.ValidationWarning"]
    """<p>If the launch template contains parameters or parameter combinations that are not valid, an error code and an error message are returned for each issue that's found.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateLaunchTemplateResult:
    out: CreateLaunchTemplateResult = {}  # type: ignore[typeddict-item]
    child_launch_template = el.find("launchTemplate")
    if child_launch_template is not None:
        import capo_ec2.types.launch_template

        out["launch_template"] = capo_ec2.types.launch_template._deserialize_ec2_query(
            child_launch_template
        )
    child_warning = el.find("warning")
    if child_warning is not None:
        import capo_ec2.types.validation_warning

        out["warning"] = capo_ec2.types.validation_warning._deserialize_ec2_query(
            child_warning
        )
    return out
