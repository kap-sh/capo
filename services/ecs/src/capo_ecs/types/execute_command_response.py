"""Generated from Smithy shape ``com.amazonaws.ecs#ExecuteCommandResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boolean
    import capo_ecs.types.session
    import capo_ecs.types.string


class ExecuteCommandResponse(TypedDict, closed=True):
    cluster_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    container_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the container.</p>"""
    container_name: NotRequired["capo_ecs.types.string.String"]
    """<p>The name of the container.</p>"""
    interactive: "capo_ecs.types.boolean.Boolean"
    """<p>Determines whether the execute command session is running in interactive mode. Amazon ECS only supports initiating interactive sessions, so you must specify <code>true</code> for this value.</p>"""
    session: NotRequired["capo_ecs.types.session.Session"]
    """<p>The details of the SSM session that was created for this instance of execute-command.</p>"""
    task_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the task.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExecuteCommandResponse:
    out: ExecuteCommandResponse = {}  # type: ignore[typeddict-item]
    if data.get("clusterArn") is not None:
        out["cluster_arn"] = data["clusterArn"]
    if data.get("containerArn") is not None:
        out["container_arn"] = data["containerArn"]
    if data.get("containerName") is not None:
        out["container_name"] = data["containerName"]
    if data.get("interactive") is not None:
        out["interactive"] = data["interactive"]
    else:
        out["interactive"] = False
    if data.get("session") is not None:
        import capo_ecs.types.session

        out["session"] = capo_ecs.types.session._deserialize_aws_json_1_1(
            data["session"]
        )
    if data.get("taskArn") is not None:
        out["task_arn"] = data["taskArn"]
    return out


def _redact_sensitive(value: ExecuteCommandResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "session" in value:
        import capo_ecs.types.session

        out["session"] = capo_ecs.types.session._redact_sensitive(value["session"])
    return out
