"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentPatternVersionFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_pattern_version_filter_value

DeploymentPatternVersionFilterValues: TypeAlias = list[
    "capo_launch_wizard.types.deployment_pattern_version_filter_value.DeploymentPatternVersionFilterValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentPatternVersionFilterValues) -> list:
    return list(value)
