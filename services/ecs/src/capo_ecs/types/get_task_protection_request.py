"""Generated from Smithy shape ``com.amazonaws.ecs#GetTaskProtectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string
    import capo_ecs.types.string_list


class GetTaskProtectionRequest(TypedDict, closed=True):
    cluster: "capo_ecs.types.string.String"
    """<p>The short name or full Amazon Resource Name (ARN) of the cluster that hosts the service that the task sets exist in.</p>"""
    tasks: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>A list of up to 100 task IDs or full ARN entries.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetTaskProtectionRequest) -> dict:
    out: dict = {}
    out["cluster"] = value["cluster"]
    if "tasks" in value:
        import capo_ecs.types.string_list

        out["tasks"] = capo_ecs.types.string_list._serialize_aws_json_1_1(
            value["tasks"]
        )
    return out
