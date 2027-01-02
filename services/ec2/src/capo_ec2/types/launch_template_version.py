"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateVersion``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.date_time
    import capo_ec2.types.launch_template_name
    import capo_ec2.types.long
    import capo_ec2.types.operator_response
    import capo_ec2.types.response_launch_template_data
    import capo_ec2.types.string
    import capo_ec2.types.version_description


class LaunchTemplateVersion(TypedDict, closed=True):
    launch_template_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the launch template.</p>"""
    launch_template_name: NotRequired[
        "capo_ec2.types.launch_template_name.LaunchTemplateName"
    ]
    """<p>The name of the launch template.</p>"""
    version_number: NotRequired["capo_ec2.types.long.Long"]
    """<p>The version number.</p>"""
    version_description: NotRequired[
        "capo_ec2.types.version_description.VersionDescription"
    ]
    """<p>The description for the version.</p>"""
    create_time: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The time the version was created.</p>"""
    created_by: NotRequired["capo_ec2.types.string.String"]
    """<p>The principal that created the version.</p>"""
    default_version: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether the version is the default version.</p>"""
    launch_template_data: NotRequired[
        "capo_ec2.types.response_launch_template_data.ResponseLaunchTemplateData"
    ]
    """<p>Information about the launch template.</p>"""
    operator: NotRequired["capo_ec2.types.operator_response.OperatorResponse"]
    """<p>The entity that manages the launch template.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateVersion:
    out: LaunchTemplateVersion = {}  # type: ignore[typeddict-item]
    child_launch_template_id = el.find("launchTemplateId")
    if child_launch_template_id is not None:
        out["launch_template_id"] = str(child_launch_template_id.text or "")
    child_launch_template_name = el.find("launchTemplateName")
    if child_launch_template_name is not None:
        out["launch_template_name"] = str(child_launch_template_name.text or "")
    child_version_number = el.find("versionNumber")
    if child_version_number is not None:
        out["version_number"] = int(child_version_number.text or "")
    child_version_description = el.find("versionDescription")
    if child_version_description is not None:
        out["version_description"] = str(child_version_description.text or "")
    child_create_time = el.find("createTime")
    if child_create_time is not None:
        import capo_ec2.types.date_time

        out["create_time"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_create_time
        )
    child_created_by = el.find("createdBy")
    if child_created_by is not None:
        out["created_by"] = str(child_created_by.text or "")
    child_default_version = el.find("defaultVersion")
    if child_default_version is not None:
        out["default_version"] = (child_default_version.text or "").lower() == "true"
    child_launch_template_data = el.find("launchTemplateData")
    if child_launch_template_data is not None:
        import capo_ec2.types.response_launch_template_data

        out["launch_template_data"] = (
            capo_ec2.types.response_launch_template_data._deserialize_ec2_query(
                child_launch_template_data
            )
        )
    child_operator = el.find("operator")
    if child_operator is not None:
        import capo_ec2.types.operator_response

        out["operator"] = capo_ec2.types.operator_response._deserialize_ec2_query(
            child_operator
        )
    return out


def _redact_sensitive(value: LaunchTemplateVersion) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "launch_template_data" in value:
        import capo_ec2.types.response_launch_template_data

        out["launch_template_data"] = (
            capo_ec2.types.response_launch_template_data._redact_sensitive(
                value["launch_template_data"]
            )
        )
    return out
