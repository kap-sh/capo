"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ListAssociatedResourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.next_token
    import capo_service_catalog_appregistry.types.resources


class ListAssociatedResourcesResponse(TypedDict, closed=True):
    resources: NotRequired["capo_service_catalog_appregistry.types.resources.Resources"]
    """<p>Information about the resources.</p>"""
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p>The token to use to get the next page of results after a previous API call. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociatedResourcesResponse:
    out: ListAssociatedResourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("resources") is not None:
        import capo_service_catalog_appregistry.types.resources

        out["resources"] = (
            capo_service_catalog_appregistry.types.resources._deserialize_json(
                data["resources"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
