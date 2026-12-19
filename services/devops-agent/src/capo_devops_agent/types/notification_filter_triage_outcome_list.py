"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationFilterTriageOutcomeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.notification_filter_triage_outcome

NotificationFilterTriageOutcomeList: TypeAlias = list[
    "capo_devops_agent.types.notification_filter_triage_outcome.NotificationFilterTriageOutcome"
]


# --- restJson1 ser/de ---
def serialize_json(value: NotificationFilterTriageOutcomeList) -> list:
    import capo_devops_agent.types.notification_filter_triage_outcome

    out: list = []
    for item in value:
        out.append(
            capo_devops_agent.types.notification_filter_triage_outcome.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> NotificationFilterTriageOutcomeList:
    import capo_devops_agent.types.notification_filter_triage_outcome

    out: NotificationFilterTriageOutcomeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_agent.types.notification_filter_triage_outcome.deserialize_json(
                item
            )
        )
    return out
