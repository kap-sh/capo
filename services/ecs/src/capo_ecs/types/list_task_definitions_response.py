"""Generated from Smithy shape ``com.amazonaws.ecs#ListTaskDefinitionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string
    import capo_ecs.types.string_list


class ListTaskDefinitionsResponse(TypedDict, closed=True):
    task_definition_arns: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>The list of task definition Amazon Resource Name (ARN) entries for the <code>ListTaskDefinitions</code> request.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListTaskDefinitions</code> request. When the results of a <code>ListTaskDefinitions</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTaskDefinitionsResponse:
    out: ListTaskDefinitionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskDefinitionArns") is not None:
        import capo_ecs.types.string_list

        out["task_definition_arns"] = (
            capo_ecs.types.string_list._deserialize_aws_json_1_1(
                data["taskDefinitionArns"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
