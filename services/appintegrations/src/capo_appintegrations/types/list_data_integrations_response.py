"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListDataIntegrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.data_integrations_list
    import capo_appintegrations.types.next_token


class ListDataIntegrationsResponse(TypedDict, closed=True):
    data_integrations: NotRequired[
        "capo_appintegrations.types.data_integrations_list.DataIntegrationsList"
    ]
    """<p>The DataIntegrations associated with this account.</p>"""
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataIntegrationsResponse:
    out: ListDataIntegrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataIntegrations") is not None:
        import capo_appintegrations.types.data_integrations_list

        out["data_integrations"] = (
            capo_appintegrations.types.data_integrations_list._deserialize_json(
                data["DataIntegrations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
