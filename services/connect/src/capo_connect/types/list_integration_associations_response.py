"""Generated from Smithy shape ``com.amazonaws.connect#ListIntegrationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.integration_association_summary_list
    import capo_connect.types.next_token


class ListIntegrationAssociationsResponse(TypedDict, closed=True):
    integration_association_summary_list: NotRequired[
        "capo_connect.types.integration_association_summary_list.IntegrationAssociationSummaryList"
    ]
    """<p>The associations.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIntegrationAssociationsResponse:
    out: ListIntegrationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationAssociationSummaryList") is not None:
        import capo_connect.types.integration_association_summary_list

        out["integration_association_summary_list"] = (
            capo_connect.types.integration_association_summary_list._deserialize_json(
                data["IntegrationAssociationSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
