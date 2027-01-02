"""Generated from Smithy shape ``com.amazonaws.ecs#UpdateTaskProtectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.failures
    import capo_ecs.types.protected_tasks


class UpdateTaskProtectionResponse(TypedDict, closed=True):
    protected_tasks: NotRequired["capo_ecs.types.protected_tasks.ProtectedTasks"]
    """<p>A list of tasks with the following information.</p> <ul> <li> <p> <code>taskArn</code>: The task ARN.</p> </li> <li> <p> <code>protectionEnabled</code>: The protection status of the task. If scale-in protection is turned on for a task, the value is <code>true</code>. Otherwise, it is <code>false</code>.</p> </li> <li> <p> <code>expirationDate</code>: The epoch time when protection for the task will expire.</p> </li> </ul>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateTaskProtectionResponse:
    out: UpdateTaskProtectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("protectedTasks") is not None:
        import capo_ecs.types.protected_tasks

        out["protected_tasks"] = (
            capo_ecs.types.protected_tasks._deserialize_aws_json_1_1(
                data["protectedTasks"]
            )
        )
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out
