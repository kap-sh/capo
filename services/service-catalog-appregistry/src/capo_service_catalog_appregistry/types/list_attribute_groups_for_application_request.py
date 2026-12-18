"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ListAttributeGroupsForApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_specifier
    import capo_service_catalog_appregistry.types.max_results
    import capo_service_catalog_appregistry.types.next_token


class ListAttributeGroupsForApplicationRequest(TypedDict, closed=True):
    application: "capo_service_catalog_appregistry.types.application_specifier.ApplicationSpecifier"
    """<p>The name or ID of the application.</p>"""
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p>This token retrieves the next page of results after a previous API call.</p>"""
    max_results: NotRequired[
        "capo_service_catalog_appregistry.types.max_results.MaxResults"
    ]
    """<p>The upper bound of the number of results to return. The value cannot exceed 25. If you omit this parameter, it defaults to 25. This value is optional.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAttributeGroupsForApplicationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAttributeGroupsForApplicationRequest:
    out: ListAttributeGroupsForApplicationRequest = {}  # type: ignore[typeddict-item]
    if data.get("application") is not None:
        out["application"] = data["application"]
    else:
        out["application"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
