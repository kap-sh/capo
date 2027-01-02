"""Generated from Smithy shape ``com.amazonaws.ecs#ListTaskDefinitionFamiliesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string
    import capo_ecs.types.string_list


class ListTaskDefinitionFamiliesResponse(TypedDict, closed=True):
    families: NotRequired["capo_ecs.types.string_list.StringList"]
    """<p>The list of task definition family names that match the <code>ListTaskDefinitionFamilies</code> request.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListTaskDefinitionFamilies</code> request. When the results of a <code>ListTaskDefinitionFamilies</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTaskDefinitionFamiliesResponse:
    out: ListTaskDefinitionFamiliesResponse = {}  # type: ignore[typeddict-item]
    if data.get("families") is not None:
        import capo_ecs.types.string_list

        out["families"] = capo_ecs.types.string_list._deserialize_aws_json_1_1(
            data["families"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
