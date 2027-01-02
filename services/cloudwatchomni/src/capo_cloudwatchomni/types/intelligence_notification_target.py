"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.intelligence_notification_target_metadata
    import capo_cloudwatchomni.types.intelligence_notification_target_type


class IntelligenceNotificationTarget(TypedDict, closed=True):
    type: "capo_cloudwatchomni.types.intelligence_notification_target_type.IntelligenceNotificationTargetType"
    """The kind of destination."""
    arn: "capo_cloudwatchomni.types.arn.Arn"
    """For slack and pagerduty, the ARN of the connected integration, as returned by ListIntegrations, in the account and Region of the configuration. This is the integration ARN, not a channel or service ARN. For sns, the ARN of a standard SNS topic in the same partition and Region, in any account. At most 1011 characters, the AWS-wide ARN limit."""
    metadata: NotRequired[
        "capo_cloudwatchomni.types.intelligence_notification_target_metadata.IntelligenceNotificationTargetMetadata"
    ]
    """Target-specific metadata. The accepted keys depend on type, and any other key is rejected with ValidationException. - slack: channel (required), the Slack channel name, and channelId (optional), the Slack channel identifier. When a target is added, the service resolves the channel name to its identifier and stores it as channelId, and notifications are posted to that identifier, so renaming the channel does not break the target. A channel the integration's app cannot see is rejected. A channelId sent with a new target must identify the named channel. No other key is accepted. - pagerduty: service_name (required), the exact, case-sensitive name of the PagerDuty service or event orchestration to page, and the optional keys serviceId (the PagerDuty service identifier), class, group, and component. No other key is accepted. - sns: absent or empty. No key is accepted."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceNotificationTarget) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.intelligence_notification_target_type

    out["type"] = (
        capo_cloudwatchomni.types.intelligence_notification_target_type._serialize_cbor(
            value["type"]
        )
    )
    out["arn"] = value["arn"]
    if "metadata" in value:
        import capo_cloudwatchomni.types.intelligence_notification_target_metadata

        out["metadata"] = (
            capo_cloudwatchomni.types.intelligence_notification_target_metadata._serialize_cbor(
                value["metadata"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> IntelligenceNotificationTarget:
    out: IntelligenceNotificationTarget = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_cloudwatchomni.types.intelligence_notification_target_type

        out["type"] = (
            capo_cloudwatchomni.types.intelligence_notification_target_type._deserialize_cbor(
                data["type"]
            )
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_cloudwatchomni.types.intelligence_notification_target_type.IntelligenceNotificationTargetType",
            "",
        )
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("metadata") is not None:
        import capo_cloudwatchomni.types.intelligence_notification_target_metadata

        out["metadata"] = (
            capo_cloudwatchomni.types.intelligence_notification_target_metadata._deserialize_cbor(
                data["metadata"]
            )
        )
    return out
