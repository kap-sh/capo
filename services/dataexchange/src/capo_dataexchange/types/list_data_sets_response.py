"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListDataSetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of_data_set_entry
    import capo_dataexchange.types.next_token


class ListDataSetsResponse(TypedDict, closed=True):
    data_sets: NotRequired[
        "capo_dataexchange.types.list_of_data_set_entry.ListOfDataSetEntry"
    ]
    """<p>The data set objects listed by the request.</p>"""
    next_token: NotRequired["capo_dataexchange.types.next_token.NextToken"]
    """<p>The token value retrieved from a previous call to access the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataSetsResponse:
    out: ListDataSetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataSets") is not None:
        import capo_dataexchange.types.list_of_data_set_entry

        out["data_sets"] = (
            capo_dataexchange.types.list_of_data_set_entry._deserialize_json(
                data["DataSets"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
