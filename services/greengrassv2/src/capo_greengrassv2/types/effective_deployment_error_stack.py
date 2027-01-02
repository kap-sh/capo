"""Generated from Smithy shape ``com.amazonaws.greengrassv2#EffectiveDeploymentErrorStack``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.effective_deployment_error_code

EffectiveDeploymentErrorStack: TypeAlias = list[
    "capo_greengrassv2.types.effective_deployment_error_code.EffectiveDeploymentErrorCode"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EffectiveDeploymentErrorStack:
    return [item for item in data if item is not None]
