"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLaunchTemplateVersionsResponseErrorItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.long
    import capo_ec2.types.response_error
    import capo_ec2.types.string


class DeleteLaunchTemplateVersionsResponseErrorItem(TypedDict, closed=True):
    launch_template_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the launch template.</p>"""
    launch_template_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the launch template.</p>"""
    version_number: NotRequired["capo_ec2.types.long.Long"]
    """<p>The version number of the launch template.</p>"""
    response_error: NotRequired["capo_ec2.types.response_error.ResponseError"]
    """<p>Information about the error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DeleteLaunchTemplateVersionsResponseErrorItem:
    out: DeleteLaunchTemplateVersionsResponseErrorItem = {}  # type: ignore[typeddict-item]
    child_launch_template_id = el.find("launchTemplateId")
    if child_launch_template_id is not None:
        out["launch_template_id"] = str(child_launch_template_id.text or "")
    child_launch_template_name = el.find("launchTemplateName")
    if child_launch_template_name is not None:
        out["launch_template_name"] = str(child_launch_template_name.text or "")
    child_version_number = el.find("versionNumber")
    if child_version_number is not None:
        out["version_number"] = int(child_version_number.text or "")
    child_response_error = el.find("responseError")
    if child_response_error is not None:
        import capo_ec2.types.response_error

        out["response_error"] = capo_ec2.types.response_error._deserialize_ec2_query(
            child_response_error
        )
    return out
