"""Generated from Smithy shape ``com.amazonaws.continuum#UpdateIntegrationInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.integration_id
    import capo_continuum.types.update_provider_configuration


class UpdateIntegrationInput(TypedDict, closed=True):
    integration_id: "capo_continuum.types.integration_id.IntegrationId"
    """<p>The identifier of the integration.</p>"""
    provider_configuration: (
        "capo_continuum.types.update_provider_configuration.UpdateProviderConfiguration"
    )
    """<p>Provider-specific changes to apply. The union member must match the integration's provider type, and only S3 integrations can be updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateIntegrationInput) -> dict:
    out: dict = {}
    import capo_continuum.types.update_provider_configuration

    out["providerConfiguration"] = (
        capo_continuum.types.update_provider_configuration._serialize_json(
            value["provider_configuration"]
        )
    )
    return out


def _redact_sensitive(value: UpdateIntegrationInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "provider_configuration" in value:
        import capo_continuum.types.update_provider_configuration

        out["provider_configuration"] = (
            capo_continuum.types.update_provider_configuration._redact_sensitive(
                value["provider_configuration"]
            )
        )
    return out
