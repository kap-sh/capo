"""Generated from Smithy shape ``com.amazonaws.machinelearning#DescribeMLModelsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_machine_learning.types.ml_models
    import capo_machine_learning.types.string_type


class DescribeMLModelsOutput(TypedDict, closed=True):
    results: NotRequired["capo_machine_learning.types.ml_models.MLModels"]
    """<p>A list of <code>MLModel</code> that meet the search criteria.</p>"""
    next_token: NotRequired["capo_machine_learning.types.string_type.StringType"]
    """<p>The ID of the next page in the paginated results that indicates at least one more page follows.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeMLModelsOutput:
    out: DescribeMLModelsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_machine_learning.types.ml_models

        out["results"] = (
            capo_machine_learning.types.ml_models._deserialize_aws_json_1_1(
                data["Results"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
