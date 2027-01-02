"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationFilterPriorityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.notification_filter_priority

NotificationFilterPriorityList: TypeAlias = list[
    "capo_devops_agent.types.notification_filter_priority.NotificationFilterPriority"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationFilterPriorityList) -> list:
    import capo_devops_agent.types.notification_filter_priority

    out: list = []
    for item in value:
        out.append(
            capo_devops_agent.types.notification_filter_priority._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> NotificationFilterPriorityList:
    import capo_devops_agent.types.notification_filter_priority

    out: NotificationFilterPriorityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_agent.types.notification_filter_priority._deserialize_json(item)
        )
    return out
