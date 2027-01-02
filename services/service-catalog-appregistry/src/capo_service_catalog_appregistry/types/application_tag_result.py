"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ApplicationTagResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_tag_status
    import capo_service_catalog_appregistry.types.next_token
    import capo_service_catalog_appregistry.types.resources_list
    import capo_service_catalog_appregistry.types.string


class ApplicationTagResult(TypedDict, closed=True):
    application_tag_status: NotRequired[
        "capo_service_catalog_appregistry.types.application_tag_status.ApplicationTagStatus"
    ]
    """<p> The application tag is in the process of being applied to a resource, was successfully applied to a resource, or failed to apply to a resource. </p>"""
    error_message: NotRequired["capo_service_catalog_appregistry.types.string.String"]
    """<p> The message returned if the call fails. </p>"""
    resources: NotRequired[
        "capo_service_catalog_appregistry.types.resources_list.ResourcesList"
    ]
    """<p> The resources associated with an application </p>"""
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p> A unique pagination token for each page of results. Make the call again with the returned token to retrieve the next page of results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApplicationTagResult:
    out: ApplicationTagResult = {}  # type: ignore[typeddict-item]
    if data.get("applicationTagStatus") is not None:
        import capo_service_catalog_appregistry.types.application_tag_status

        out["application_tag_status"] = (
            capo_service_catalog_appregistry.types.application_tag_status._deserialize_json(
                data["applicationTagStatus"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("resources") is not None:
        import capo_service_catalog_appregistry.types.resources_list

        out["resources"] = (
            capo_service_catalog_appregistry.types.resources_list._deserialize_json(
                data["resources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
