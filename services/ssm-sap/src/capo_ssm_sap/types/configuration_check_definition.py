"""Generated from Smithy shape ``com.amazonaws.ssmsap#ConfigurationCheckDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_type_list
    import capo_ssm_sap.types.configuration_check_type


class ConfigurationCheckDefinition(TypedDict, closed=True):
    id: NotRequired[
        "capo_ssm_sap.types.configuration_check_type.ConfigurationCheckType"
    ]
    """<p>The unique identifier of the configuration check.</p>"""
    name: NotRequired["str"]
    """<p>The name of the configuration check.</p>"""
    description: NotRequired["str"]
    """<p>A description of what the configuration check validates.</p>"""
    applicable_application_types: NotRequired[
        "capo_ssm_sap.types.application_type_list.ApplicationTypeList"
    ]
    """<p>The list of SSMSAP application types that this configuration check can be evaluated against.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationCheckDefinition:
    out: ConfigurationCheckDefinition = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        import capo_ssm_sap.types.configuration_check_type

        out["id"] = capo_ssm_sap.types.configuration_check_type._deserialize_json(
            data["Id"]
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ApplicableApplicationTypes") is not None:
        import capo_ssm_sap.types.application_type_list

        out["applicable_application_types"] = (
            capo_ssm_sap.types.application_type_list._deserialize_json(
                data["ApplicableApplicationTypes"]
            )
        )
    return out
