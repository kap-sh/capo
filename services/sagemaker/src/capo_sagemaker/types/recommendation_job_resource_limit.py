"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationJobResourceLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_number_of_tests
    import capo_sagemaker.types.max_parallel_of_tests


class RecommendationJobResourceLimit(TypedDict, closed=True):
    max_number_of_tests: NotRequired[
        "capo_sagemaker.types.max_number_of_tests.MaxNumberOfTests"
    ]
    """<p>Defines the maximum number of load tests.</p>"""
    max_parallel_of_tests: NotRequired[
        "capo_sagemaker.types.max_parallel_of_tests.MaxParallelOfTests"
    ]
    """<p>Defines the maximum number of parallel load tests.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationJobResourceLimit) -> dict:
    out: dict = {}
    if "max_number_of_tests" in value:
        out["MaxNumberOfTests"] = value["max_number_of_tests"]
    if "max_parallel_of_tests" in value:
        out["MaxParallelOfTests"] = value["max_parallel_of_tests"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> RecommendationJobResourceLimit:
    out: RecommendationJobResourceLimit = {}  # type: ignore[typeddict-item]
    if data.get("MaxNumberOfTests") is not None:
        out["max_number_of_tests"] = data["MaxNumberOfTests"]
    if data.get("MaxParallelOfTests") is not None:
        out["max_parallel_of_tests"] = data["MaxParallelOfTests"]
    return out
