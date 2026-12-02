"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetIntelligenceConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.account_id
    import capo_cloudwatchomni.types.auto_investigation_entry_list
    import capo_cloudwatchomni.types.intelligence_kms_key_arn
    import capo_cloudwatchomni.types.intelligence_notification_target_list


class GetIntelligenceConfigurationOutput(TypedDict, closed=True):
    account_id: "capo_cloudwatchomni.types.account_id.AccountId"
    """The AWS account ID this configuration applies to."""
    intelligence_enabled: NotRequired["bool"]
    """Whether Observations, which detects anomalies and correlates them into observations, is enabled for the account. It is false when the account has not enabled it. Observations is in preview release and is subject to change."""
    kms_key_arn: NotRequired[
        "capo_cloudwatchomni.types.intelligence_kms_key_arn.IntelligenceKmsKeyArn"
    ]
    """The currently active KMS key ARN for customer-managed encryption, if configured."""
    updated_at: "datetime.datetime"
    """ISO-8601 timestamp of the last update."""
    created_at: "datetime.datetime"
    """ISO-8601 timestamp of initial creation."""
    notification_targets: NotRequired[
        "capo_cloudwatchomni.types.intelligence_notification_target_list.IntelligenceNotificationTargetList"
    ]
    """The destinations Intelligence notifications are sent to. Every entry carries its service-assigned targetId. Observations is in preview release and is subject to change."""
    auto_investigations: NotRequired[
        "capo_cloudwatchomni.types.auto_investigation_entry_list.AutoInvestigationEntryList"
    ]
    """The automatic-investigation entries for the account in this Region. Absent or empty means automatic investigations are off. Observations is in preview release and is subject to change."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetIntelligenceConfigurationOutput) -> dict:
    out: dict = {}
    out["accountId"] = value["account_id"]
    if "intelligence_enabled" in value:
        out["intelligenceEnabled"] = value["intelligence_enabled"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["updatedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["createdAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "notification_targets" in value:
        import capo_cloudwatchomni.types.intelligence_notification_target_list

        out["notificationTargets"] = (
            capo_cloudwatchomni.types.intelligence_notification_target_list.serialize_cbor(
                value["notification_targets"]
            )
        )
    if "auto_investigations" in value:
        import capo_cloudwatchomni.types.auto_investigation_entry_list

        out["autoInvestigations"] = (
            capo_cloudwatchomni.types.auto_investigation_entry_list.serialize_cbor(
                value["auto_investigations"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> GetIntelligenceConfigurationOutput:
    out: GetIntelligenceConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    if data.get("intelligenceEnabled") is not None:
        out["intelligence_enabled"] = data["intelligenceEnabled"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("notificationTargets") is not None:
        import capo_cloudwatchomni.types.intelligence_notification_target_list

        out["notification_targets"] = (
            capo_cloudwatchomni.types.intelligence_notification_target_list.deserialize_cbor(
                data["notificationTargets"]
            )
        )
    if data.get("autoInvestigations") is not None:
        import capo_cloudwatchomni.types.auto_investigation_entry_list

        out["auto_investigations"] = (
            capo_cloudwatchomni.types.auto_investigation_entry_list.deserialize_cbor(
                data["autoInvestigations"]
            )
        )
    return out
