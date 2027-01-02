"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#DisassociateResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_specifier
    import capo_service_catalog_appregistry.types.resource_specifier
    import capo_service_catalog_appregistry.types.resource_type


class DisassociateResourceRequest(TypedDict, closed=True):
    application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier"
    """<p>The name or ID of the application.</p>"""
    resource_type: "capo_service_catalog_appregistry.types.resource_type.ResourceType"
    """<p>The type of the resource that is being disassociated.</p>"""
    resource: (
        "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier"
    )
    """<p>The name or ID of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateResourceRequest) -> dict:
    out: dict = {}
    return out
