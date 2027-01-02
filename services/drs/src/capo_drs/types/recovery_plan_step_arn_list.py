"""Generated from Smithy shape ``com.amazonaws.drs#RecoveryPlanStepArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.strict_drsarn

RecoveryPlanStepArnList: TypeAlias = list["capo_drs.types.strict_drsarn.StrictDRSARN"]


# --- restJson1 ser/de ---
def _serialize_json(value: RecoveryPlanStepArnList) -> list:
    return list(value)
