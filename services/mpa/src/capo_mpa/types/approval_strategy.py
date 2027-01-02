"""Generated from Smithy shape ``com.amazonaws.mpa#ApprovalStrategy``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mpa.errors import SerializationError
from capo_mpa.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mpa.types.mof_n_approval_strategy


class ApprovalStrategyMofNMember(TypedDict, closed=True):
    MofN: "capo_mpa.types.mof_n_approval_strategy.MofNApprovalStrategy"


ApprovalStrategy: TypeAlias = ApprovalStrategyMofNMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ApprovalStrategy) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ApprovalStrategy: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "MofN" in value:
        import capo_mpa.types.mof_n_approval_strategy

        return {
            "MofN": capo_mpa.types.mof_n_approval_strategy._serialize_json(
                value["MofN"]
            )
        }
    else:
        raise SerializationError("ApprovalStrategy: no variant present")
