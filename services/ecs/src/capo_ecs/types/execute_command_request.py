"""Generated from Smithy shape ``com.amazonaws.ecs#ExecuteCommandRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boolean
    import capo_ecs.types.string


class ExecuteCommandRequest(TypedDict, closed=True):
    cluster: NotRequired["capo_ecs.types.string.String"]
    """<p>The Amazon Resource Name (ARN) or short name of the cluster the task is running in. If you do not specify a cluster, the default cluster is assumed.</p>"""
    container: NotRequired["capo_ecs.types.string.String"]
    """<p>The name of the container to execute the command on. A container name only needs to be specified for tasks containing multiple containers.</p>"""
    command: "capo_ecs.types.string.String"
    """<p>The command to run on the container.</p>"""
    interactive: "capo_ecs.types.boolean.Boolean"
    """<p>Use this flag to run your command in interactive mode.</p>"""
    task: "capo_ecs.types.string.String"
    """<p>The Amazon Resource Name (ARN) or ID of the task the container is part of.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecuteCommandRequest) -> dict:
    out: dict = {}
    if "cluster" in value:
        out["cluster"] = value["cluster"]
    if "container" in value:
        out["container"] = value["container"]
    out["command"] = value["command"]
    out["interactive"] = value["interactive"]
    out["task"] = value["task"]
    return out
