"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeAlgorithmResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.algorithm


class DescribeAlgorithmResponse(TypedDict, closed=True):
    algorithm: NotRequired["capo_personalize.types.algorithm.Algorithm"]
    """<p>A listing of the properties of the algorithm.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAlgorithmResponse:
    out: DescribeAlgorithmResponse = {}  # type: ignore[typeddict-item]
    if data.get("algorithm") is not None:
        import capo_personalize.types.algorithm

        out["algorithm"] = capo_personalize.types.algorithm._deserialize_aws_json_1_1(
            data["algorithm"]
        )
    return out
