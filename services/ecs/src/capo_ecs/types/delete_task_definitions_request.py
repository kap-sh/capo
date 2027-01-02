"""Generated from Smithy shape ``com.amazonaws.ecs#DeleteTaskDefinitionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string_list


class DeleteTaskDefinitionsRequest(TypedDict, closed=True):
    task_definitions: "capo_ecs.types.string_list.StringList"
    """<p>The <code>family</code> and <code>revision</code> (<code>family:revision</code>) or full Amazon Resource Name (ARN) of the task definition to delete. You must specify a <code>revision</code>.</p> <p>You can specify up to 10 task definitions as a comma separated list.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteTaskDefinitionsRequest) -> dict:
    out: dict = {}
    import capo_ecs.types.string_list

    out["taskDefinitions"] = capo_ecs.types.string_list._serialize_aws_json_1_1(
        value["task_definitions"]
    )
    return out
