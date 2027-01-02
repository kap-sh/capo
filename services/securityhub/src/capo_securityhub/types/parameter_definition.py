"""Generated from Smithy shape ``com.amazonaws.securityhub#ParameterDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_options
    import capo_securityhub.types.non_empty_string


class ParameterDefinition(TypedDict, closed=True):
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Description of a control parameter. </p>"""
    configuration_options: NotRequired[
        "capo_securityhub.types.configuration_options.ConfigurationOptions"
    ]
    """<p> The options for customizing a control parameter. Customization options vary based on the data type of the parameter. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ParameterDefinition:
    out: ParameterDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ConfigurationOptions") is not None:
        import capo_securityhub.types.configuration_options

        out["configuration_options"] = (
            capo_securityhub.types.configuration_options._deserialize_json(
                data["ConfigurationOptions"]
            )
        )
    return out
