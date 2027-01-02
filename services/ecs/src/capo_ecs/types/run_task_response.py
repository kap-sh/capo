"""Generated from Smithy shape ``com.amazonaws.ecs#RunTaskResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.failures
    import capo_ecs.types.tasks


class RunTaskResponse(TypedDict, closed=True):
    tasks: NotRequired["capo_ecs.types.tasks.Tasks"]
    """<p>A full description of the tasks that were run. The tasks that were successfully placed on your cluster are described here.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p> <p>For information about how to address failures, see <a href="https://docs.aws.amazon.com/AmazonECS/latest/developerguide/service-event-messages.html#service-event-messages-list">Service event messages</a> and <a href="https://docs.aws.amazon.com/AmazonECS/latest/developerguide/api_failures_messages.html">API failure reasons</a> in the <i>Amazon Elastic Container Service Developer Guide</i>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RunTaskResponse:
    out: RunTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_ecs.types.tasks

        out["tasks"] = capo_ecs.types.tasks._deserialize_aws_json_1_1(data["tasks"])
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out


def _redact_sensitive(value: RunTaskResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tasks" in value:
        import capo_ecs.types.tasks

        out["tasks"] = capo_ecs.types.tasks._redact_sensitive(value["tasks"])
    return out
