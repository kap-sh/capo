"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanStage``."""

from typing import Literal, TypeAlias, cast

"""Which offering stage a plan read resolves against, echoed back on the returned plan. Selects whether the read targets the latest authored draft or the published offering customers see."""
PlanStage: TypeAlias = Literal[
    "DRAFT",
    "PUBLISHED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PlanStage) -> str:
    return value


def _deserialize_json(data: str) -> PlanStage:
    return cast(PlanStage, data)
