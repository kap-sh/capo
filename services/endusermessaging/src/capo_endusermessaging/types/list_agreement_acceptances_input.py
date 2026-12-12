"""Generated from Smithy shape ``com.amazonaws.endusermessaging#ListAgreementAcceptancesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.filter_list
    import capo_endusermessaging.types.max_results
    import capo_endusermessaging.types.next_token


class ListAgreementAcceptancesInput(TypedDict, closed=True):
    max_results: NotRequired["capo_endusermessaging.types.max_results.MaxResults"]
    """<p>The maximum number of results to return for each page. The default and the maximum are 100.</p>"""
    next_token: NotRequired["capo_endusermessaging.types.next_token.NextToken"]
    """<p>The token to retrieve the next page of results. Specify the nextToken value that a previous response returned.</p>"""
    filters: NotRequired["capo_endusermessaging.types.filter_list.FilterList"]
    """<p>The filters to apply to the list. The supported filter names are agreementName and acceptanceStatus.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAgreementAcceptancesInput) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "filters" in value:
        import capo_endusermessaging.types.filter_list

        out["filters"] = capo_endusermessaging.types.filter_list.serialize_json(
            value["filters"]
        )
    return out


def deserialize_json(data: dict) -> ListAgreementAcceptancesInput:
    out: ListAgreementAcceptancesInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("filters") is not None:
        import capo_endusermessaging.types.filter_list

        out["filters"] = capo_endusermessaging.types.filter_list.deserialize_json(
            data["filters"]
        )
    return out
