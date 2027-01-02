"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.notification_filter_association_id_list
    import capo_devops_agent.types.notification_filter_priority_list
    import capo_devops_agent.types.notification_filter_triage_outcome_list


class NotificationFilter(TypedDict, closed=True):
    priorities: NotRequired[
        "capo_devops_agent.types.notification_filter_priority_list.NotificationFilterPriorityList"
    ]
    """<p>The investigation priorities that post to the integration. AWS Ops Agent doesn't post updates about an investigation whose priority isn't in this list.</p>"""
    source_association_ids: NotRequired[
        "capo_devops_agent.types.notification_filter_association_id_list.NotificationFilterAssociationIdList"
    ]
    """<p>The IDs of the associations, in the same agent space, whose investigations post to the integration. An investigation's source is the integration that started it. An investigation without a source always matches. Valid only on Slack and Microsoft Teams associations.</p>"""
    excluded_triage_outcomes: NotRequired[
        "capo_devops_agent.types.notification_filter_triage_outcome_list.NotificationFilterTriageOutcomeList"
    ]
    """<p>The triage outcomes whose notices AWS Ops Agent leaves out. <code>LINKED</code> leaves out notices that triage linked an incident to another investigation, and <code>SKIPPED</code> leaves out notices that triage skipped one. A left-out outcome also leaves out the later notice when the incident is unlinked, unskipped or canceled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationFilter) -> dict:
    out: dict = {}
    if "priorities" in value:
        import capo_devops_agent.types.notification_filter_priority_list

        out["priorities"] = (
            capo_devops_agent.types.notification_filter_priority_list._serialize_json(
                value["priorities"]
            )
        )
    if "source_association_ids" in value:
        import capo_devops_agent.types.notification_filter_association_id_list

        out["sourceAssociationIds"] = (
            capo_devops_agent.types.notification_filter_association_id_list._serialize_json(
                value["source_association_ids"]
            )
        )
    if "excluded_triage_outcomes" in value:
        import capo_devops_agent.types.notification_filter_triage_outcome_list

        out["excludedTriageOutcomes"] = (
            capo_devops_agent.types.notification_filter_triage_outcome_list._serialize_json(
                value["excluded_triage_outcomes"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NotificationFilter:
    out: NotificationFilter = {}  # type: ignore[typeddict-item]
    if data.get("priorities") is not None:
        import capo_devops_agent.types.notification_filter_priority_list

        out["priorities"] = (
            capo_devops_agent.types.notification_filter_priority_list._deserialize_json(
                data["priorities"]
            )
        )
    if data.get("sourceAssociationIds") is not None:
        import capo_devops_agent.types.notification_filter_association_id_list

        out["source_association_ids"] = (
            capo_devops_agent.types.notification_filter_association_id_list._deserialize_json(
                data["sourceAssociationIds"]
            )
        )
    if data.get("excludedTriageOutcomes") is not None:
        import capo_devops_agent.types.notification_filter_triage_outcome_list

        out["excluded_triage_outcomes"] = (
            capo_devops_agent.types.notification_filter_triage_outcome_list._deserialize_json(
                data["excludedTriageOutcomes"]
            )
        )
    return out
