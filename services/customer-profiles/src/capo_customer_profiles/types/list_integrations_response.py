"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.integration_list
    import capo_customer_profiles.types.token


class ListIntegrationsResponse(TypedDict, closed=True):
    items: NotRequired["capo_customer_profiles.types.integration_list.IntegrationList"]
    """<p>The list of ListIntegrations instances.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>The pagination token from the previous ListIntegrations API call.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIntegrationsResponse:
    out: ListIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.integration_list

        out["items"] = capo_customer_profiles.types.integration_list._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
