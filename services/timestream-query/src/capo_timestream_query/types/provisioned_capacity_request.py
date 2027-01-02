"""Generated from Smithy shape ``com.amazonaws.timestreamquery#ProvisionedCapacityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.account_settings_notification_configuration
    import capo_timestream_query.types.query_tcu


class ProvisionedCapacityRequest(TypedDict, closed=True):
    target_query_tcu: "capo_timestream_query.types.query_tcu.QueryTCU"
    """<p>The target compute capacity for querying data, specified in Timestream Compute Units (TCUs).</p>"""
    notification_configuration: NotRequired[
        "capo_timestream_query.types.account_settings_notification_configuration.AccountSettingsNotificationConfiguration"
    ]
    """<p>Configuration settings for notifications related to the provisioned capacity update.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ProvisionedCapacityRequest) -> dict:
    out: dict = {}
    out["TargetQueryTCU"] = value["target_query_tcu"]
    if "notification_configuration" in value:
        import capo_timestream_query.types.account_settings_notification_configuration

        out["NotificationConfiguration"] = (
            capo_timestream_query.types.account_settings_notification_configuration._serialize_aws_json_1_0(
                value["notification_configuration"]
            )
        )
    return out
