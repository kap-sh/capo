"""Generated from Smithy shape ``com.amazonaws.frauddetector#OutcomeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.outcome

OutcomeList: TypeAlias = list["capo_frauddetector.types.outcome.Outcome"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OutcomeList:
    import capo_frauddetector.types.outcome

    out: OutcomeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.outcome._deserialize_aws_json_1_1(item))
    return out
