"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#ConfigurationDefinitionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.configuration_parameters_map


class ConfigurationDefinitionSummary(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The ID of the configuration definition.</p>"""
    type: NotRequired["str"]
    """<p>The type of the Quick Setup configuration used by the configuration definition.</p>"""
    type_version: NotRequired["str"]
    """<p>The version of the Quick Setup type used by the configuration definition.</p>"""
    first_class_parameters: NotRequired[
        "capo_ssm_quicksetup.types.configuration_parameters_map.ConfigurationParametersMap"
    ]
    """<p>The common parameters and values for the configuration definition.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationDefinitionSummary:
    out: ConfigurationDefinitionSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("TypeVersion") is not None:
        out["type_version"] = data["TypeVersion"]
    if data.get("FirstClassParameters") is not None:
        import capo_ssm_quicksetup.types.configuration_parameters_map

        out["first_class_parameters"] = (
            capo_ssm_quicksetup.types.configuration_parameters_map._deserialize_json(
                data["FirstClassParameters"]
            )
        )
    return out
