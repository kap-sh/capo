"""Generated from Smithy shape ``com.amazonaws.appintegrations#ListDataIntegrationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.data_integration_associations_list
    import capo_appintegrations.types.next_token


class ListDataIntegrationAssociationsResponse(TypedDict, closed=True):
    data_integration_associations: NotRequired[
        "capo_appintegrations.types.data_integration_associations_list.DataIntegrationAssociationsList"
    ]
    """<p>The Amazon Resource Name (ARN) and unique ID of the DataIntegration association.</p>"""
    next_token: NotRequired["capo_appintegrations.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataIntegrationAssociationsResponse:
    out: ListDataIntegrationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataIntegrationAssociations") is not None:
        import capo_appintegrations.types.data_integration_associations_list

        out["data_integration_associations"] = (
            capo_appintegrations.types.data_integration_associations_list._deserialize_json(
                data["DataIntegrationAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
