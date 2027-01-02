"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#Resource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.arn
    import capo_service_catalog_appregistry.types.resource_integrations
    import capo_service_catalog_appregistry.types.resource_specifier
    import capo_service_catalog_appregistry.types.timestamp


class Resource(TypedDict, closed=True):
    name: NotRequired[
        "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier"
    ]
    """<p>The name of the resource.</p>"""
    arn: NotRequired["capo_service_catalog_appregistry.types.arn.Arn"]
    """<p>The Amazon resource name (ARN) of the resource.</p>"""
    association_time: NotRequired[
        "capo_service_catalog_appregistry.types.timestamp.Timestamp"
    ]
    """<p>The time the resource was associated with the application.</p>"""
    integrations: NotRequired[
        "capo_service_catalog_appregistry.types.resource_integrations.ResourceIntegrations"
    ]
    """<p>The service integration information about the resource. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Resource:
    out: Resource = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("associationTime") is not None:
        import capo_service_catalog_appregistry.types.timestamp

        out["association_time"] = (
            capo_service_catalog_appregistry.types.timestamp._deserialize_json(
                data["associationTime"]
            )
        )
    if data.get("integrations") is not None:
        import capo_service_catalog_appregistry.types.resource_integrations

        out["integrations"] = (
            capo_service_catalog_appregistry.types.resource_integrations._deserialize_json(
                data["integrations"]
            )
        )
    return out
