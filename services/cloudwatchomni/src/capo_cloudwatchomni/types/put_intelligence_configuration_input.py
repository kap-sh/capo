"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#PutIntelligenceConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.auto_investigation_entry_list
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.intelligence_kms_key_arn
    import capo_cloudwatchomni.types.intelligence_notification_target_list


class PutIntelligenceConfigurationInput(TypedDict, closed=True):
    intelligence_enabled: NotRequired["bool"]
    """Whether to enable Observations, which detects anomalies and correlates them into observations, for the calling account. Set it to true to enable and to false to disable. Observations is in preview release and is subject to change."""
    kms_key_arn: NotRequired[
        "capo_cloudwatchomni.types.intelligence_kms_key_arn.IntelligenceKmsKeyArn"
    ]
    """Optional KMS key ARN to configure customer-managed encryption for anomaly data. The key must be in the calling account and in the current Region. A key in another account or another Region fails with ValidationException and nothing is saved."""
    remove_kms_key: NotRequired["bool"]
    """Set to true to disassociate the configured KMS key. Mutually exclusive with kmsKeyArn; the service returns ValidationException if both are provided."""
    client_token: NotRequired["capo_cloudwatchomni.types.client_token.ClientToken"]
    """A token that identifies the request: 1 to 64 printable ASCII characters, with no spaces. For this operation, the token does not make a retry safe: the service checks only its format, and does not store the token or compare it with earlier requests, so a request sent again with the same token is processed again as a new request, not answered with the first result. Sending the same settings again saves them again, and a notification target sent without a targetId is added again with a new targetId. A retry fails with ConflictException only if another update of the configuration is saved while the retry is being processed. To find out whether an earlier attempt was saved, call GetIntelligenceConfiguration."""
    notification_targets: NotRequired[
        "capo_cloudwatchomni.types.intelligence_notification_target_list.IntelligenceNotificationTargetList"
    ]
    """The destinations Intelligence notifications are sent to. Omit it to leave the stored targets unchanged, send an empty list to remove all targets, and send any other list to replace the stored list in full. Send a new entry without a targetId; the service assigns one. For an existing entry, echo its targetId and its target, including metadata, unchanged; its filter may change. Every write that changes the list re-validates all of its targets, and if any target fails, the request fails with ValidationException and nothing is stored. A save that adds a target, or changes the filter of a stored target, needs Intelligence already enabled on the account and not turned off by the same request, permission to view observations (cloudwatch:ListObservations), and kms:Decrypt on the configuration's customer managed key when one is set. A save that adds a slack or pagerduty target, or changes its filter, also needs cloudwatch:InvokeIntegration on its integration. A save that adds an sns target also needs sns:GetTopicAttributes on its topic. Removing targets and sending an empty list need none of these. The list replaces the targets stored when the service reads the configuration for this request, so of two requests that change the targets one after the other, the later one replaces the list the earlier one saved. If the stored targets change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for the targets: the service compares against the targets it read for this request. Observations is in preview release and is subject to change."""
    auto_investigations: NotRequired[
        "capo_cloudwatchomni.types.auto_investigation_entry_list.AutoInvestigationEntryList"
    ]
    """The automatic-investigation entries for the account in this Region. Omit it to leave the stored entries unchanged, send an empty list to turn automatic investigations off, and send any other list to replace the stored entries in full. An entry for the stored integration sent without minimumSeverity keeps the stored minimumSeverity. Each entry names the ARN of an active AWS DevOps Agent integration in the account and Region. For each entry that the request adds, or whose integration or effective minimumSeverity it changes, the caller needs permission to view and to invoke that integration. At most one entry is accepted, and it covers the entire account. If any check fails, the request fails and nothing is stored. If the stored entries change while the request is being saved, the request fails with ConflictException and nothing is stored, so the caller reads the configuration again and retries. There is no version member to send for these entries: the service compares against the entries it read for this request. Observations is in preview release and is subject to change."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutIntelligenceConfigurationInput) -> dict:
    out: dict = {}
    if "intelligence_enabled" in value:
        out["intelligenceEnabled"] = value["intelligence_enabled"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "remove_kms_key" in value:
        out["removeKmsKey"] = value["remove_kms_key"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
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


def deserialize_cbor(data: dict) -> PutIntelligenceConfigurationInput:
    out: PutIntelligenceConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("intelligenceEnabled") is not None:
        out["intelligence_enabled"] = data["intelligenceEnabled"]
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("removeKmsKey") is not None:
        out["remove_kms_key"] = data["removeKmsKey"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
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
