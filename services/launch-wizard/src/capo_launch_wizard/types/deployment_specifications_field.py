"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentSpecificationsField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.allowed_values
    import capo_launch_wizard.types.specifications_conditional_data


class DeploymentSpecificationsField(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the deployment specification.</p>"""
    description: NotRequired["str"]
    """<p>The description of the deployment specification.</p>"""
    allowed_values: NotRequired["capo_launch_wizard.types.allowed_values.AllowedValues"]
    """<p>The allowed values of the deployment specification.</p>"""
    required: NotRequired["str"]
    """<p>Indicates if the deployment specification is required.</p>"""
    conditionals: NotRequired[
        "capo_launch_wizard.types.specifications_conditional_data.SpecificationsConditionalData"
    ]
    """<p>The conditionals used for the deployment specification.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentSpecificationsField:
    out: DeploymentSpecificationsField = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("allowedValues") is not None:
        import capo_launch_wizard.types.allowed_values

        out["allowed_values"] = (
            capo_launch_wizard.types.allowed_values._deserialize_json(
                data["allowedValues"]
            )
        )
    if data.get("required") is not None:
        out["required"] = data["required"]
    if data.get("conditionals") is not None:
        import capo_launch_wizard.types.specifications_conditional_data

        out["conditionals"] = (
            capo_launch_wizard.types.specifications_conditional_data._deserialize_json(
                data["conditionals"]
            )
        )
    return out
