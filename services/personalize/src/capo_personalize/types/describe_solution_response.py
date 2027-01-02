"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeSolutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.solution


class DescribeSolutionResponse(TypedDict, closed=True):
    solution: NotRequired["capo_personalize.types.solution.Solution"]
    """<p>An object that describes the solution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSolutionResponse:
    out: DescribeSolutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("solution") is not None:
        import capo_personalize.types.solution

        out["solution"] = capo_personalize.types.solution._deserialize_aws_json_1_1(
            data["solution"]
        )
    return out
