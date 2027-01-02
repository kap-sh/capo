"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteLaunchTemplateVersionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.launch_template_id
    import capo_ec2.types.launch_template_name
    import capo_ec2.types.version_string_list


class DeleteLaunchTemplateVersionsRequest(TypedDict, closed=True):
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    launch_template_id: NotRequired[
        "capo_ec2.types.launch_template_id.LaunchTemplateId"
    ]
    """<p>The ID of the launch template.</p> <p>You must specify either the launch template ID or the launch template name, but not both.</p>"""
    launch_template_name: NotRequired[
        "capo_ec2.types.launch_template_name.LaunchTemplateName"
    ]
    """<p>The name of the launch template.</p> <p>You must specify either the launch template ID or the launch template name, but not both.</p>"""
    versions: NotRequired["capo_ec2.types.version_string_list.VersionStringList"]
    """<p>The version numbers of one or more launch template versions to delete. You can specify up to 200 launch template version numbers.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteLaunchTemplateVersionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "launch_template_id" in value:
        pairs.append(
            (f"{key_prefix}LaunchTemplateId", str(value["launch_template_id"]))
        )
    if "launch_template_name" in value:
        pairs.append(
            (f"{key_prefix}LaunchTemplateName", str(value["launch_template_name"]))
        )
    if "versions" in value:
        import capo_ec2.types.version_string_list

        capo_ec2.types.version_string_list._serialize_ec2_query(
            value["versions"], pairs, f"{key_prefix}LaunchTemplateVersion"
        )
