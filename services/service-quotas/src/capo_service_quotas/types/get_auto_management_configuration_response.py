"""Generated from Smithy shape ``com.amazonaws.servicequotas#GetAutoManagementConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_quotas.types.amazon_resource_name
    import capo_service_quotas.types.exclusion_quota_list
    import capo_service_quotas.types.opt_in_level
    import capo_service_quotas.types.opt_in_status
    import capo_service_quotas.types.opt_in_type


class GetAutoManagementConfigurationResponse(TypedDict, closed=True):
    opt_in_level: NotRequired["capo_service_quotas.types.opt_in_level.OptInLevel"]
    """<p>Information on the opt-in level for Automatic Management. Only Amazon Web Services account level is supported.</p>"""
    opt_in_type: NotRequired["capo_service_quotas.types.opt_in_type.OptInType"]
    """<p>Information on the opt-in type for Automatic Management. There are two modes: Notify only and Notify and Auto-Adjust. Currently, only NotifyOnly is available.</p>"""
    notification_arn: NotRequired[
        "capo_service_quotas.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/notifications/latest/userguide/resource-level-permissions.html#rlp-table">User Notifications</a> Amazon Resource Name (ARN) for Automatic Management notifications.</p>"""
    opt_in_status: NotRequired["capo_service_quotas.types.opt_in_status.OptInStatus"]
    """<p>Status on whether Automatic Management is started or stopped.</p>"""
    exclusion_list: NotRequired[
        "capo_service_quotas.types.exclusion_quota_list.ExclusionQuotaList"
    ]
    """<p>List of Amazon Web Services services excluded from Automatic Management. You won't be notified of Service Quotas utilization for Amazon Web Services services added to the Automatic Management exclusion list. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAutoManagementConfigurationResponse:
    out: GetAutoManagementConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("OptInLevel") is not None:
        import capo_service_quotas.types.opt_in_level

        out["opt_in_level"] = (
            capo_service_quotas.types.opt_in_level._deserialize_aws_json_1_1(
                data["OptInLevel"]
            )
        )
    if data.get("OptInType") is not None:
        import capo_service_quotas.types.opt_in_type

        out["opt_in_type"] = (
            capo_service_quotas.types.opt_in_type._deserialize_aws_json_1_1(
                data["OptInType"]
            )
        )
    if data.get("NotificationArn") is not None:
        out["notification_arn"] = data["NotificationArn"]
    if data.get("OptInStatus") is not None:
        import capo_service_quotas.types.opt_in_status

        out["opt_in_status"] = (
            capo_service_quotas.types.opt_in_status._deserialize_aws_json_1_1(
                data["OptInStatus"]
            )
        )
    if data.get("ExclusionList") is not None:
        import capo_service_quotas.types.exclusion_quota_list

        out["exclusion_list"] = (
            capo_service_quotas.types.exclusion_quota_list._deserialize_aws_json_1_1(
                data["ExclusionList"]
            )
        )
    return out
