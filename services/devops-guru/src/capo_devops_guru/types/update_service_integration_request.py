"""Generated from Smithy shape ``com.amazonaws.devopsguru#UpdateServiceIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.update_service_integration_config


class UpdateServiceIntegrationRequest(TypedDict, closed=True):
    service_integration: "capo_devops_guru.types.update_service_integration_config.UpdateServiceIntegrationConfig"
    """<p> An <code>IntegratedServiceConfig</code> object used to specify the integrated service you want to update, and whether you want to update it to enabled or disabled. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateServiceIntegrationRequest) -> dict:
    out: dict = {}
    import capo_devops_guru.types.update_service_integration_config

    out["ServiceIntegration"] = (
        capo_devops_guru.types.update_service_integration_config._serialize_json(
            value["service_integration"]
        )
    )
    return out
