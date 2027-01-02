"""Generated from Smithy shape ``com.amazonaws.personalize#ListSolutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.next_token
    import capo_personalize.types.solutions


class ListSolutionsResponse(TypedDict, closed=True):
    solutions: NotRequired["capo_personalize.types.solutions.Solutions"]
    """<p>A list of the current solutions.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of solutions (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSolutionsResponse:
    out: ListSolutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("solutions") is not None:
        import capo_personalize.types.solutions

        out["solutions"] = capo_personalize.types.solutions._deserialize_aws_json_1_1(
            data["solutions"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
