"""Generated from Smithy shape ``com.amazonaws.sagemaker#ConditionStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.condition_outcome


class ConditionStepMetadata(TypedDict, closed=True):
    outcome: NotRequired["capo_sagemaker.types.condition_outcome.ConditionOutcome"]
    """<p>The outcome of the Condition step evaluation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConditionStepMetadata:
    out: ConditionStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Outcome") is not None:
        import capo_sagemaker.types.condition_outcome

        out["outcome"] = (
            capo_sagemaker.types.condition_outcome._deserialize_aws_json_1_1(
                data["Outcome"]
            )
        )
    return out
