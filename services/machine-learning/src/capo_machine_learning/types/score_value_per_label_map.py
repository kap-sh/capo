"""Generated from Smithy shape ``com.amazonaws.machinelearning#ScoreValuePerLabelMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_machine_learning.types.label
    import capo_machine_learning.types.score_value

ScoreValuePerLabelMap: TypeAlias = dict[
    "capo_machine_learning.types.label.Label",
    "capo_machine_learning.types.score_value.ScoreValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ScoreValuePerLabelMap:
    out: ScoreValuePerLabelMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = float(value)
    return out
