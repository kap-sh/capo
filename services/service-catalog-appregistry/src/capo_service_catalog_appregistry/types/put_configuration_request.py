"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#PutConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.app_registry_configuration


class PutConfigurationRequest(TypedDict, closed=True):
    configuration: "capo_service_catalog_appregistry.types.app_registry_configuration.AppRegistryConfiguration"
    """<p> Associates a <code>TagKey</code> configuration to an account. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutConfigurationRequest) -> dict:
    out: dict = {}
    import capo_service_catalog_appregistry.types.app_registry_configuration

    out["configuration"] = (
        capo_service_catalog_appregistry.types.app_registry_configuration._serialize_json(
            value["configuration"]
        )
    )
    return out
