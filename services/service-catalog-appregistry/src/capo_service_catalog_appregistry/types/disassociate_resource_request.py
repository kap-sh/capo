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
def serialize_json(value: DisassociateResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateResourceRequest:
    out: DisassociateResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        out["application"] = data["application"]
    else:
        out["application"] = ""
    if data.get("resourceType") is not None:
        import capo_service_catalog_appregistry.types.resource_type

        out["resource_type"] = (
            capo_service_catalog_appregistry.types.resource_type.deserialize_json(
                data["resourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_service_catalog_appregistry.types.resource_type.ResourceType", ""
        )
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    else:
        out["resource"] = ""
    return out
