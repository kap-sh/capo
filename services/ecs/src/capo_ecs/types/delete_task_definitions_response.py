"""Generated from Smithy shape ``com.amazonaws.ecs#DeleteTaskDefinitionsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.failures
    import capo_ecs.types.task_definition_list


class DeleteTaskDefinitionsResponse(TypedDict, closed=True):
    task_definitions: NotRequired[
        "capo_ecs.types.task_definition_list.TaskDefinitionList"
    ]
    """<p>The list of deleted task definitions.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteTaskDefinitionsResponse:
    out: DeleteTaskDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskDefinitions") is not None:
        import capo_ecs.types.task_definition_list

        out["task_definitions"] = (
            capo_ecs.types.task_definition_list._deserialize_aws_json_1_1(
                data["taskDefinitions"]
            )
        )
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out


def _redact_sensitive(value: DeleteTaskDefinitionsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "task_definitions" in value:
        import capo_ecs.types.task_definition_list

        out["task_definitions"] = capo_ecs.types.task_definition_list._redact_sensitive(
            value["task_definitions"]
        )
    return out
