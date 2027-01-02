"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentPatternVersionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_pattern_version_filter_key
    import capo_launch_wizard.types.deployment_pattern_version_filter_values


class DeploymentPatternVersionFilter(TypedDict, closed=True):
    name: "capo_launch_wizard.types.deployment_pattern_version_filter_key.DeploymentPatternVersionFilterKey"
    """<p>The name of the filter attribute. Specifies which attribute to filter on when querying deployment pattern versions.</p>"""
    values: "capo_launch_wizard.types.deployment_pattern_version_filter_values.DeploymentPatternVersionFilterValues"
    """<p>The values to filter by. Contains the specific values to match against when filtering deployment pattern versions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentPatternVersionFilter) -> dict:
    out: dict = {}
    import capo_launch_wizard.types.deployment_pattern_version_filter_key

    out["name"] = (
        capo_launch_wizard.types.deployment_pattern_version_filter_key._serialize_json(
            value["name"]
        )
    )
    import capo_launch_wizard.types.deployment_pattern_version_filter_values

    out["values"] = (
        capo_launch_wizard.types.deployment_pattern_version_filter_values._serialize_json(
            value["values"]
        )
    )
    return out
