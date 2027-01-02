"""Generated from Smithy shape ``com.amazonaws.glue#GetBlueprintRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.blueprint_runs
    import capo_glue.types.generic_string


class GetBlueprintRunsResponse(TypedDict, closed=True):
    blueprint_runs: NotRequired["capo_glue.types.blueprint_runs.BlueprintRuns"]
    """<p>Returns a list of <code>BlueprintRun</code> objects.</p>"""
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if not all blueprint runs have been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBlueprintRunsResponse:
    out: GetBlueprintRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("BlueprintRuns") is not None:
        import capo_glue.types.blueprint_runs

        out["blueprint_runs"] = (
            capo_glue.types.blueprint_runs._deserialize_aws_json_1_1(
                data["BlueprintRuns"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
