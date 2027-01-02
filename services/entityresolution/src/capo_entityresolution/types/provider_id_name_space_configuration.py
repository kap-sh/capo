"""Generated from Smithy shape ``com.amazonaws.entityresolution#ProviderIdNameSpaceConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class ProviderIdNameSpaceConfiguration(TypedDict, closed=True):
    description: NotRequired["str"]
    """<p>The description of the ID namespace.</p>"""
    provider_target_configuration_definition: NotRequired["object"]
    """<p>Configurations required for the target ID namespace.</p>"""
    provider_source_configuration_definition: NotRequired["object"]
    """<p>Configurations required for the source ID namespace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProviderIdNameSpaceConfiguration:
    out: ProviderIdNameSpaceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("providerTargetConfigurationDefinition") is not None:
        out["provider_target_configuration_definition"] = data[
            "providerTargetConfigurationDefinition"
        ]
    if data.get("providerSourceConfigurationDefinition") is not None:
        out["provider_source_configuration_definition"] = data[
            "providerSourceConfigurationDefinition"
        ]
    return out
