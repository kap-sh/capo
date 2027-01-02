"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ListApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.application_summaries
    import capo_service_catalog_appregistry.types.next_token


class ListApplicationsResponse(TypedDict, closed=True):
    applications: NotRequired[
        "capo_service_catalog_appregistry.types.application_summaries.ApplicationSummaries"
    ]
    """<p>This list of applications.</p>"""
    next_token: NotRequired[
        "capo_service_catalog_appregistry.types.next_token.NextToken"
    ]
    """<p>The token to use to get the next page of results after a previous API call. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("applications") is not None:
        import capo_service_catalog_appregistry.types.application_summaries

        out["applications"] = (
            capo_service_catalog_appregistry.types.application_summaries._deserialize_json(
                data["applications"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
