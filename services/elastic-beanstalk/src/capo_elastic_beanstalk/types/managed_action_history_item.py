"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ManagedActionHistoryItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.action_history_status
    import capo_elastic_beanstalk.types.action_type
    import capo_elastic_beanstalk.types.failure_type
    import capo_elastic_beanstalk.types.string
    import capo_elastic_beanstalk.types.timestamp


class ManagedActionHistoryItem(TypedDict, closed=True):
    action_id: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>A unique identifier for the managed action.</p>"""
    action_type: NotRequired["capo_elastic_beanstalk.types.action_type.ActionType"]
    """<p>The type of the managed action.</p>"""
    action_description: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>A description of the managed action.</p>"""
    failure_type: NotRequired["capo_elastic_beanstalk.types.failure_type.FailureType"]
    """<p>If the action failed, the type of failure.</p>"""
    status: NotRequired[
        "capo_elastic_beanstalk.types.action_history_status.ActionHistoryStatus"
    ]
    """<p>The status of the action.</p>"""
    failure_description: NotRequired["capo_elastic_beanstalk.types.string.String"]
    """<p>If the action failed, a description of the failure.</p>"""
    executed_time: NotRequired["capo_elastic_beanstalk.types.timestamp.Timestamp"]
    """<p>The date and time that the action started executing.</p>"""
    finished_time: NotRequired["capo_elastic_beanstalk.types.timestamp.Timestamp"]
    """<p>The date and time that the action finished executing.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ManagedActionHistoryItem:
    out: ManagedActionHistoryItem = {}  # type: ignore[typeddict-item]
    child_action_id = el.find("ActionId")
    if child_action_id is not None:
        out["action_id"] = str(child_action_id.text or "")
    child_action_type = el.find("ActionType")
    if child_action_type is not None:
        import capo_elastic_beanstalk.types.action_type

        out["action_type"] = (
            capo_elastic_beanstalk.types.action_type._deserialize_query(
                child_action_type
            )
        )
    child_action_description = el.find("ActionDescription")
    if child_action_description is not None:
        out["action_description"] = str(child_action_description.text or "")
    child_failure_type = el.find("FailureType")
    if child_failure_type is not None:
        import capo_elastic_beanstalk.types.failure_type

        out["failure_type"] = (
            capo_elastic_beanstalk.types.failure_type._deserialize_query(
                child_failure_type
            )
        )
    child_status = el.find("Status")
    if child_status is not None:
        import capo_elastic_beanstalk.types.action_history_status

        out["status"] = (
            capo_elastic_beanstalk.types.action_history_status._deserialize_query(
                child_status
            )
        )
    child_failure_description = el.find("FailureDescription")
    if child_failure_description is not None:
        out["failure_description"] = str(child_failure_description.text or "")
    child_executed_time = el.find("ExecutedTime")
    if child_executed_time is not None:
        import capo_elastic_beanstalk.types.timestamp

        out["executed_time"] = (
            capo_elastic_beanstalk.types.timestamp._deserialize_query(
                child_executed_time
            )
        )
    child_finished_time = el.find("FinishedTime")
    if child_finished_time is not None:
        import capo_elastic_beanstalk.types.timestamp

        out["finished_time"] = (
            capo_elastic_beanstalk.types.timestamp._deserialize_query(
                child_finished_time
            )
        )
    return out
