"""Generated from Smithy shape ``com.amazonaws.lambdaweb#ListWebFunctionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_web.types.function_summary_list
    import capo_lambda_web.types.next_token


class ListWebFunctionsResponse(TypedDict, closed=True):
    functions: "capo_lambda_web.types.function_summary_list.FunctionSummaryList"
    """<p>A list of web function summaries.</p>"""
    next_token: NotRequired["capo_lambda_web.types.next_token.NextToken"]
    """<p>The pagination token that's included if more results are available. Use this value as the <code>nextToken</code> request parameter in a subsequent call to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWebFunctionsResponse:
    out: ListWebFunctionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("functions") is not None:
        import capo_lambda_web.types.function_summary_list

        out["functions"] = (
            capo_lambda_web.types.function_summary_list._deserialize_json(
                data["functions"]
            )
        )
    else:
        out["functions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
