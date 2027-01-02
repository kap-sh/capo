"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAccountAuditConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_configurations
    import capo_iot.types.audit_notification_target_configurations
    import capo_iot.types.role_arn


class DescribeAccountAuditConfigurationResponse(TypedDict, closed=True):
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The ARN of the role that grants permission to IoT to access information about your devices, policies, certificates, and other items as required when performing an audit.</p> <p>On the first call to <code>UpdateAccountAuditConfiguration</code>, this parameter is required.</p>"""
    audit_notification_target_configurations: NotRequired[
        "capo_iot.types.audit_notification_target_configurations.AuditNotificationTargetConfigurations"
    ]
    """<p>Information about the targets to which audit notifications are sent for this account.</p>"""
    audit_check_configurations: NotRequired[
        "capo_iot.types.audit_check_configurations.AuditCheckConfigurations"
    ]
    """<p>Which audit checks are enabled and disabled for this account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAccountAuditConfigurationResponse:
    out: DescribeAccountAuditConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("auditNotificationTargetConfigurations") is not None:
        import capo_iot.types.audit_notification_target_configurations

        out["audit_notification_target_configurations"] = (
            capo_iot.types.audit_notification_target_configurations._deserialize_json(
                data["auditNotificationTargetConfigurations"]
            )
        )
    if data.get("auditCheckConfigurations") is not None:
        import capo_iot.types.audit_check_configurations

        out["audit_check_configurations"] = (
            capo_iot.types.audit_check_configurations._deserialize_json(
                data["auditCheckConfigurations"]
            )
        )
    return out
