"""Generated from Smithy shape ``com.amazonaws.ssoadmin#DescribeInstanceAccessControlAttributeConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.instance_access_control_attribute_configuration
    import capo_sso_admin.types.instance_access_control_attribute_configuration_status
    import capo_sso_admin.types.instance_access_control_attribute_configuration_status_reason


class DescribeInstanceAccessControlAttributeConfigurationResponse(
    TypedDict, closed=True
):
    status: NotRequired[
        "capo_sso_admin.types.instance_access_control_attribute_configuration_status.InstanceAccessControlAttributeConfigurationStatus"
    ]
    """<p>The status of the attribute configuration process.</p>"""
    status_reason: NotRequired[
        "capo_sso_admin.types.instance_access_control_attribute_configuration_status_reason.InstanceAccessControlAttributeConfigurationStatusReason"
    ]
    """<p>Provides more details about the current status of the specified attribute.</p>"""
    instance_access_control_attribute_configuration: NotRequired[
        "capo_sso_admin.types.instance_access_control_attribute_configuration.InstanceAccessControlAttributeConfiguration"
    ]
    """<p>Gets the list of IAM Identity Center identity store attributes that have been added to your ABAC configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeInstanceAccessControlAttributeConfigurationResponse:
    out: DescribeInstanceAccessControlAttributeConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sso_admin.types.instance_access_control_attribute_configuration_status

        out["status"] = (
            capo_sso_admin.types.instance_access_control_attribute_configuration_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusReason") is not None:
        out["status_reason"] = data["StatusReason"]
    if data.get("InstanceAccessControlAttributeConfiguration") is not None:
        import capo_sso_admin.types.instance_access_control_attribute_configuration

        out["instance_access_control_attribute_configuration"] = (
            capo_sso_admin.types.instance_access_control_attribute_configuration._deserialize_aws_json_1_1(
                data["InstanceAccessControlAttributeConfiguration"]
            )
        )
    return out
