"""Generated from Smithy shape ``com.amazonaws.personalize#UpdateSolutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class UpdateSolutionResponse(TypedDict, closed=True):
    solution_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The same solution Amazon Resource Name (ARN) as given in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateSolutionResponse:
    out: UpdateSolutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("solutionArn") is not None:
        out["solution_arn"] = data["solutionArn"]
    return out
