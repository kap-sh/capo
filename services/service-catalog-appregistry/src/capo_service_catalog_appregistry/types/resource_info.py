"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ResourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.arn
    import capo_service_catalog_appregistry.types.options
    import capo_service_catalog_appregistry.types.resource_details
    import capo_service_catalog_appregistry.types.resource_specifier
    import capo_service_catalog_appregistry.types.resource_type


class ResourceInfo(TypedDict, closed=True):
    name: NotRequired[
        "capo_service_catalog_appregistry.types.resource_specifier.ResourceSpecifier"
    ]
    """<p>The name of the resource.</p>"""
    arn: NotRequired["capo_service_catalog_appregistry.types.arn.Arn"]
    """<p>The Amazon resource name (ARN) that specifies the resource across services.</p>"""
    resource_type: NotRequired[
        "capo_service_catalog_appregistry.types.resource_type.ResourceType"
    ]
    """<p> Provides information about the Service Catalog App Registry resource type. </p>"""
    resource_details: NotRequired[
        "capo_service_catalog_appregistry.types.resource_details.ResourceDetails"
    ]
    """<p> The details related to the resource. </p>"""
    options: NotRequired["capo_service_catalog_appregistry.types.options.Options"]
    """<p> Determines whether an application tag is applied or skipped. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceInfo:
    out: ResourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("resourceType") is not None:
        import capo_service_catalog_appregistry.types.resource_type

        out["resource_type"] = (
            capo_service_catalog_appregistry.types.resource_type._deserialize_json(
                data["resourceType"]
            )
        )
    if data.get("resourceDetails") is not None:
        import capo_service_catalog_appregistry.types.resource_details

        out["resource_details"] = (
            capo_service_catalog_appregistry.types.resource_details._deserialize_json(
                data["resourceDetails"]
            )
        )
    if data.get("options") is not None:
        import capo_service_catalog_appregistry.types.options

        out["options"] = (
            capo_service_catalog_appregistry.types.options._deserialize_json(
                data["options"]
            )
        )
    return out
