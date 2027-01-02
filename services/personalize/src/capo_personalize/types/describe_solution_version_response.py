"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeSolutionVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.solution_version


class DescribeSolutionVersionResponse(TypedDict, closed=True):
    solution_version: NotRequired[
        "capo_personalize.types.solution_version.SolutionVersion"
    ]
    """<p>The solution version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeSolutionVersionResponse:
    out: DescribeSolutionVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("solutionVersion") is not None:
        import capo_personalize.types.solution_version

        out["solution_version"] = (
            capo_personalize.types.solution_version._deserialize_aws_json_1_1(
                data["solutionVersion"]
            )
        )
    return out
