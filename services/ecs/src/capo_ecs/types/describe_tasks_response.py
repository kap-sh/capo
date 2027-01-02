"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeTasksResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.failures
    import capo_ecs.types.tasks


class DescribeTasksResponse(TypedDict, closed=True):
    tasks: NotRequired["capo_ecs.types.tasks.Tasks"]
    """<p>The list of tasks.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTasksResponse:
    out: DescribeTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_ecs.types.tasks

        out["tasks"] = capo_ecs.types.tasks._deserialize_aws_json_1_1(data["tasks"])
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out


def _redact_sensitive(value: DescribeTasksResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tasks" in value:
        import capo_ecs.types.tasks

        out["tasks"] = capo_ecs.types.tasks._redact_sensitive(value["tasks"])
    return out
