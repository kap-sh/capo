"""Generated from Smithy shape ``com.amazonaws.textract#HumanLoopActivationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.human_loop_activation_reasons
    import capo_textract.types.human_loop_arn
    import capo_textract.types.synthesized_json_human_loop_activation_conditions_evaluation_results


class HumanLoopActivationOutput(TypedDict, closed=True):
    human_loop_arn: NotRequired["capo_textract.types.human_loop_arn.HumanLoopArn"]
    """<p>The Amazon Resource Name (ARN) of the HumanLoop created.</p>"""
    human_loop_activation_reasons: NotRequired[
        "capo_textract.types.human_loop_activation_reasons.HumanLoopActivationReasons"
    ]
    """<p>Shows if and why human review was needed.</p>"""
    human_loop_activation_conditions_evaluation_results: NotRequired[
        "capo_textract.types.synthesized_json_human_loop_activation_conditions_evaluation_results.SynthesizedJsonHumanLoopActivationConditionsEvaluationResults"
    ]
    """<p>Shows the result of condition evaluations, including those conditions which activated a human review.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HumanLoopActivationOutput:
    out: HumanLoopActivationOutput = {}  # type: ignore[typeddict-item]
    if data.get("HumanLoopArn") is not None:
        out["human_loop_arn"] = data["HumanLoopArn"]
    if data.get("HumanLoopActivationReasons") is not None:
        import capo_textract.types.human_loop_activation_reasons

        out["human_loop_activation_reasons"] = (
            capo_textract.types.human_loop_activation_reasons._deserialize_aws_json_1_1(
                data["HumanLoopActivationReasons"]
            )
        )
    if data.get("HumanLoopActivationConditionsEvaluationResults") is not None:
        out["human_loop_activation_conditions_evaluation_results"] = data[
            "HumanLoopActivationConditionsEvaluationResults"
        ]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> HumanLoopActivationOutput:
    out: HumanLoopActivationOutput = {}  # type: ignore[typeddict-item]
    if data.get("HumanLoopArn") is not None:
        out["human_loop_arn"] = data["HumanLoopArn"]
    if data.get("HumanLoopActivationReasons") is not None:
        import capo_textract.types.human_loop_activation_reasons

        out["human_loop_activation_reasons"] = (
            capo_textract.types.human_loop_activation_reasons._deserialize_cbor(
                data["HumanLoopActivationReasons"]
            )
        )
    if data.get("HumanLoopActivationConditionsEvaluationResults") is not None:
        out["human_loop_activation_conditions_evaluation_results"] = data[
            "HumanLoopActivationConditionsEvaluationResults"
        ]
    return out
