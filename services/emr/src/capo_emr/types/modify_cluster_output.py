"""Generated from Smithy shape ``com.amazonaws.emr#ModifyClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean_object
    import capo_emr.types.integer


class ModifyClusterOutput(TypedDict, closed=True):
    step_concurrency_level: NotRequired["capo_emr.types.integer.Integer"]
    """<p>The number of steps that can be executed concurrently.</p>"""
    extended_support: NotRequired["capo_emr.types.boolean_object.BooleanObject"]
    """<p>Reserved.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModifyClusterOutput:
    out: ModifyClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("StepConcurrencyLevel") is not None:
        out["step_concurrency_level"] = data["StepConcurrencyLevel"]
    if data.get("ExtendedSupport") is not None:
        out["extended_support"] = data["ExtendedSupport"]
    return out
