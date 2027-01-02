"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#GetApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_arn
    import capo_service_catalog_appregistry.types.application_id
    import capo_service_catalog_appregistry.types.application_tag_definition
    import capo_service_catalog_appregistry.types.association_count
    import capo_service_catalog_appregistry.types.description
    import capo_service_catalog_appregistry.types.integrations
    import capo_service_catalog_appregistry.types.name
    import capo_service_catalog_appregistry.types.tags
    import capo_service_catalog_appregistry.types.timestamp


class GetApplicationResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_service_catalog_appregistry.types.application_id.ApplicationId"
    ]
    """<p>The identifier of the application.</p>"""
    arn: NotRequired[
        "capo_service_catalog_appregistry.types.application_arn.ApplicationArn"
    ]
    """<p>The Amazon resource name (ARN) that specifies the application across services.</p>"""
    name: NotRequired["capo_service_catalog_appregistry.types.name.Name"]
    """<p>The name of the application. The name must be unique in the region in which you are creating the application.</p>"""
    description: NotRequired[
        "capo_service_catalog_appregistry.types.description.Description"
    ]
    """<p>The description of the application.</p>"""
    creation_time: NotRequired[
        "capo_service_catalog_appregistry.types.timestamp.Timestamp"
    ]
    """<p>The ISO-8601 formatted timestamp of the moment when the application was created.</p>"""
    last_update_time: NotRequired[
        "capo_service_catalog_appregistry.types.timestamp.Timestamp"
    ]
    """<p>The ISO-8601 formatted timestamp of the moment when the application was last updated.</p>"""
    associated_resource_count: (
        "capo_service_catalog_appregistry.types.association_count.AssociationCount"
    )
    """<p>The number of top-level resources that were registered as part of this application.</p>"""
    tags: NotRequired["capo_service_catalog_appregistry.types.tags.Tags"]
    """<p>Key-value pairs associated with the application.</p>"""
    integrations: NotRequired[
        "capo_service_catalog_appregistry.types.integrations.Integrations"
    ]
    """<p> The information about the integration of the application with other services, such as Resource Groups. </p>"""
    application_tag: NotRequired[
        "capo_service_catalog_appregistry.types.application_tag_definition.ApplicationTagDefinition"
    ]
    """<p> A key-value pair that identifies an associated resource. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetApplicationResponse:
    out: GetApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("creationTime") is not None:
        import capo_service_catalog_appregistry.types.timestamp

        out["creation_time"] = (
            capo_service_catalog_appregistry.types.timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("lastUpdateTime") is not None:
        import capo_service_catalog_appregistry.types.timestamp

        out["last_update_time"] = (
            capo_service_catalog_appregistry.types.timestamp._deserialize_json(
                data["lastUpdateTime"]
            )
        )
    if data.get("associatedResourceCount") is not None:
        out["associated_resource_count"] = data["associatedResourceCount"]
    else:
        out["associated_resource_count"] = 0
    if data.get("tags") is not None:
        import capo_service_catalog_appregistry.types.tags

        out["tags"] = capo_service_catalog_appregistry.types.tags._deserialize_json(
            data["tags"]
        )
    if data.get("integrations") is not None:
        import capo_service_catalog_appregistry.types.integrations

        out["integrations"] = (
            capo_service_catalog_appregistry.types.integrations._deserialize_json(
                data["integrations"]
            )
        )
    if data.get("applicationTag") is not None:
        import capo_service_catalog_appregistry.types.application_tag_definition

        out["application_tag"] = (
            capo_service_catalog_appregistry.types.application_tag_definition._deserialize_json(
                data["applicationTag"]
            )
        )
    return out
