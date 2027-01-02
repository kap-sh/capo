"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ListConfiguredAudienceModelAssociationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.configured_audience_model_association_summary_list
    import capo_cleanrooms.types.pagination_token


class ListConfiguredAudienceModelAssociationsOutput(TypedDict, closed=True):
    configured_audience_model_association_summaries: "capo_cleanrooms.types.configured_audience_model_association_summary_list.ConfiguredAudienceModelAssociationSummaryList"
    """<p>Summaries of the configured audience model associations that you requested.</p>"""
    next_token: NotRequired["capo_cleanrooms.types.pagination_token.PaginationToken"]
    """<p>The token value provided to access the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfiguredAudienceModelAssociationsOutput:
    out: ListConfiguredAudienceModelAssociationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("configuredAudienceModelAssociationSummaries") is not None:
        import capo_cleanrooms.types.configured_audience_model_association_summary_list

        out["configured_audience_model_association_summaries"] = (
            capo_cleanrooms.types.configured_audience_model_association_summary_list._deserialize_json(
                data["configuredAudienceModelAssociationSummaries"]
            )
        )
    else:
        out["configured_audience_model_association_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
