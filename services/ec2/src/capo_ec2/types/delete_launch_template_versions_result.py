"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLaunchTemplateVersionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.delete_launch_template_versions_response_error_set
    import capo_ec2.types.delete_launch_template_versions_response_success_set


class DeleteLaunchTemplateVersionsResult(TypedDict, closed=True):
    successfully_deleted_launch_template_versions: NotRequired[
        "capo_ec2.types.delete_launch_template_versions_response_success_set.DeleteLaunchTemplateVersionsResponseSuccessSet"
    ]
    """<p>Information about the launch template versions that were successfully deleted.</p>"""
    unsuccessfully_deleted_launch_template_versions: NotRequired[
        "capo_ec2.types.delete_launch_template_versions_response_error_set.DeleteLaunchTemplateVersionsResponseErrorSet"
    ]
    """<p>Information about the launch template versions that could not be deleted.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteLaunchTemplateVersionsResult:
    out: DeleteLaunchTemplateVersionsResult = {}  # type: ignore[typeddict-item]
    child_successfully_deleted_launch_template_versions = el.find(
        "successfullyDeletedLaunchTemplateVersionSet"
    )
    if child_successfully_deleted_launch_template_versions is not None:
        import capo_ec2.types.delete_launch_template_versions_response_success_set

        out["successfully_deleted_launch_template_versions"] = (
            capo_ec2.types.delete_launch_template_versions_response_success_set._deserialize_ec2_query(
                child_successfully_deleted_launch_template_versions
            )
        )
    child_unsuccessfully_deleted_launch_template_versions = el.find(
        "unsuccessfullyDeletedLaunchTemplateVersionSet"
    )
    if child_unsuccessfully_deleted_launch_template_versions is not None:
        import capo_ec2.types.delete_launch_template_versions_response_error_set

        out["unsuccessfully_deleted_launch_template_versions"] = (
            capo_ec2.types.delete_launch_template_versions_response_error_set._deserialize_ec2_query(
                child_unsuccessfully_deleted_launch_template_versions
            )
        )
    return out
