"""Generated from Smithy shape ``com.amazonaws.ssoadmin#UpdateInstanceAccessControlAttributeConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_access_control_attribute_configuration
    import capo_sso_admin.types.instance_arn


class UpdateInstanceAccessControlAttributeConfigurationRequest(TypedDict, closed=True):
    instance_arn: "capo_sso_admin.types.instance_arn.InstanceArn"
    """<p>The ARN of the IAM Identity Center instance under which the operation will be executed.</p>"""
    instance_access_control_attribute_configuration: "capo_sso_admin.types.instance_access_control_attribute_configuration.InstanceAccessControlAttributeConfiguration"
    """<p>Updates the attributes for your ABAC configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: UpdateInstanceAccessControlAttributeConfigurationRequest,
) -> dict:
    out: dict = {}
    out["InstanceArn"] = value["instance_arn"]
    import capo_sso_admin.types.instance_access_control_attribute_configuration

    out["InstanceAccessControlAttributeConfiguration"] = (
        capo_sso_admin.types.instance_access_control_attribute_configuration._serialize_aws_json_1_1(
            value["instance_access_control_attribute_configuration"]
        )
    )
    return out
