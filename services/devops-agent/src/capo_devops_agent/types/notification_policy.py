"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.notification_delivery_status
    import capo_devops_agent.types.notification_filter


class NotificationPolicy(TypedDict, closed=True):
    delivery: NotRequired[
        "capo_devops_agent.types.notification_delivery_status.NotificationDeliveryStatus"
    ]
    """<p>Whether AWS Ops Agent posts notifications to the integration. <code>DISABLED</code> stops investigation updates, mitigation updates, custom agent notifications and triage notices. If you omit this field, notifications are on.</p>"""
    filter: NotRequired[
        "capo_devops_agent.types.notification_filter.NotificationFilter"
    ]
    """<p>Chooses which investigations post to the integration. A post goes to the integration only when it matches every field that you set. If you omit this field, every investigation posts. The filter doesn't apply to custom agent notifications.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationPolicy) -> dict:
    out: dict = {}
    if "delivery" in value:
        import capo_devops_agent.types.notification_delivery_status

        out["delivery"] = (
            capo_devops_agent.types.notification_delivery_status._serialize_json(
                value["delivery"]
            )
        )
    if "filter" in value:
        import capo_devops_agent.types.notification_filter

        out["filter"] = capo_devops_agent.types.notification_filter._serialize_json(
            value["filter"]
        )
    return out


def _deserialize_json(data: dict) -> NotificationPolicy:
    out: NotificationPolicy = {}  # type: ignore[typeddict-item]
    if data.get("delivery") is not None:
        import capo_devops_agent.types.notification_delivery_status

        out["delivery"] = (
            capo_devops_agent.types.notification_delivery_status._deserialize_json(
                data["delivery"]
            )
        )
    if data.get("filter") is not None:
        import capo_devops_agent.types.notification_filter

        out["filter"] = capo_devops_agent.types.notification_filter._deserialize_json(
            data["filter"]
        )
    return out
