"""Generated from Smithy shape ``com.amazonaws.personalize#ListSolutionVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.next_token
    import capo_personalize.types.solution_versions


class ListSolutionVersionsResponse(TypedDict, closed=True):
    solution_versions: NotRequired[
        "capo_personalize.types.solution_versions.SolutionVersions"
    ]
    """<p>A list of solution versions describing the version properties.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of solution versions (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSolutionVersionsResponse:
    out: ListSolutionVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("solutionVersions") is not None:
        import capo_personalize.types.solution_versions

        out["solution_versions"] = (
            capo_personalize.types.solution_versions._deserialize_aws_json_1_1(
                data["solutionVersions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
