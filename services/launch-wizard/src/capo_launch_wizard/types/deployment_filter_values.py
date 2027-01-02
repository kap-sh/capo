"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_filter_value

DeploymentFilterValues: TypeAlias = list[
    "capo_launch_wizard.types.deployment_filter_value.DeploymentFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentFilterValues) -> list:
    return list(value)
