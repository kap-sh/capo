"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_filter_key
    import capo_launch_wizard.types.deployment_filter_values


class DeploymentFilter(TypedDict, closed=True):
    name: NotRequired[
        "capo_launch_wizard.types.deployment_filter_key.DeploymentFilterKey"
    ]
    """<p>The name of the filter. Filter names are case-sensitive.</p>"""
    values: NotRequired[
        "capo_launch_wizard.types.deployment_filter_values.DeploymentFilterValues"
    ]
    """<p>The filter values. Filter values are case-sensitive. If you specify multiple values for a filter, the values are joined with an <code>OR</code>, and the request returns all results that match any of the specified values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeploymentFilter) -> dict:
    out: dict = {}
    if "name" in value:
        import capo_launch_wizard.types.deployment_filter_key

        out["name"] = capo_launch_wizard.types.deployment_filter_key._serialize_json(
            value["name"]
        )
    if "values" in value:
        import capo_launch_wizard.types.deployment_filter_values

        out["values"] = (
            capo_launch_wizard.types.deployment_filter_values._serialize_json(
                value["values"]
            )
        )
    return out
