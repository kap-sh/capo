"""Generated from Smithy shape ``com.amazonaws.cloud9#ListEnvironmentsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloud9.types.environment_id_list
    import capo_cloud9.types.string


class ListEnvironmentsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_cloud9.types.string.String"]
    """<p>If there are more than 25 items in the list, only the first 25 items are returned, along with a unique string called a <i>next token</i>. To get the next batch of items in the list, call this operation again, adding the next token to the call.</p>"""
    environment_ids: NotRequired[
        "capo_cloud9.types.environment_id_list.EnvironmentIdList"
    ]
    """<p>The list of environment identifiers.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEnvironmentsResult:
    out: ListEnvironmentsResult = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("environmentIds") is not None:
        import capo_cloud9.types.environment_id_list

        out["environment_ids"] = (
            capo_cloud9.types.environment_id_list._deserialize_aws_json_1_1(
                data["environmentIds"]
            )
        )
    return out
