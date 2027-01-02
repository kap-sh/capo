"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#Integrations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.resource_group


class Integrations(TypedDict, closed=True):
    resource_group: NotRequired[
        "capo_service_catalog_appregistry.types.resource_group.ResourceGroup"
    ]
    """<p> The information about the resource group integration.</p>"""
    application_tag_resource_group: NotRequired[
        "capo_service_catalog_appregistry.types.resource_group.ResourceGroup"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Integrations:
    out: Integrations = {}  # type: ignore[typeddict-item]
    if data.get("resourceGroup") is not None:
        import capo_service_catalog_appregistry.types.resource_group

        out["resource_group"] = (
            capo_service_catalog_appregistry.types.resource_group._deserialize_json(
                data["resourceGroup"]
            )
        )
    if data.get("applicationTagResourceGroup") is not None:
        import capo_service_catalog_appregistry.types.resource_group

        out["application_tag_resource_group"] = (
            capo_service_catalog_appregistry.types.resource_group._deserialize_json(
                data["applicationTagResourceGroup"]
            )
        )
    return out
