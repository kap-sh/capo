"""Generated from Smithy shape ``com.amazonaws.iot#PolicyTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.policy_target

PolicyTargets: TypeAlias = list["capo_iot.types.policy_target.PolicyTarget"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyTargets:
    return [item for item in data if item is not None]
