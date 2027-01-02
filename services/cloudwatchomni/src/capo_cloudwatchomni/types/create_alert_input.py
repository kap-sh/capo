"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#CreateAlertInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.notification_rule_list
    import capo_cloudwatchomni.types.profile_id
    import capo_cloudwatchomni.types.rule
    import capo_cloudwatchomni.types.space_id
    import capo_cloudwatchomni.types.tag_map


class CreateAlertInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space to create the alert in."""
    profile_id: "capo_cloudwatchomni.types.profile_id.ProfileId"
    """The ID of the access profile the alert uses to evaluate its query and execute notifications. The caller supplies it: there is no managed alert profile, and the service does not pick one on the caller's behalf."""
    name: "str"
    """Alert name, for display. Max 256 (the AlarmName budget). Not the alert's identity: the backend mints a separate uuid as the {@link AlertId}, so the name need not be unique within a space and addressing an alert never depends on it. UpdateAlert accepts a new name to rename the alert."""
    description: NotRequired["str"]
    """An optional description of the alert."""
    rule: "capo_cloudwatchomni.types.rule.Rule"
    """The rule that defines how the alert is evaluated."""
    notifications_enabled: NotRequired["bool"]
    """Whether actions (notifications) are enabled for this alert. Defaults to true when omitted."""
    tags: NotRequired["capo_cloudwatchomni.types.tag_map.TagMap"]
    """The tags to associate with the alert."""
    notification_rules: NotRequired[
        "capo_cloudwatchomni.types.notification_rule_list.NotificationRuleList"
    ]
    """The notification rules that determine when and where notifications are sent."""
    client_token: NotRequired["str"]
    """Idempotency token for safe retries. Retrying with the same token within the idempotency window returns the original alert instead of creating a duplicate."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateAlertInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["profileId"] = value["profile_id"]
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_cloudwatchomni.types.rule

    out["rule"] = capo_cloudwatchomni.types.rule._serialize_cbor(value["rule"])
    if "notifications_enabled" in value:
        out["notificationsEnabled"] = value["notifications_enabled"]
    if "tags" in value:
        import capo_cloudwatchomni.types.tag_map

        out["tags"] = capo_cloudwatchomni.types.tag_map._serialize_cbor(value["tags"])
    if "notification_rules" in value:
        import capo_cloudwatchomni.types.notification_rule_list

        out["notificationRules"] = (
            capo_cloudwatchomni.types.notification_rule_list._serialize_cbor(
                value["notification_rules"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out
