"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListDataGrantsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of_data_grant_summary_entry
    import capo_dataexchange.types.next_token


class ListDataGrantsResponse(TypedDict, closed=True):
    data_grant_summaries: NotRequired[
        "capo_dataexchange.types.list_of_data_grant_summary_entry.ListOfDataGrantSummaryEntry"
    ]
    """<p>An object that contains a list of data grant information.</p>"""
    next_token: NotRequired["capo_dataexchange.types.next_token.NextToken"]
    """<p>The pagination token used to retrieve the next page of results for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataGrantsResponse:
    out: ListDataGrantsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataGrantSummaries") is not None:
        import capo_dataexchange.types.list_of_data_grant_summary_entry

        out["data_grant_summaries"] = (
            capo_dataexchange.types.list_of_data_grant_summary_entry._deserialize_json(
                data["DataGrantSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
