"""Generated from Smithy shape ``com.amazonaws.securitylake#ListDataLakeExceptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_exception_list
    import capo_securitylake.types.next_token


class ListDataLakeExceptionsResponse(TypedDict, closed=True):
    exceptions: NotRequired[
        "capo_securitylake.types.data_lake_exception_list.DataLakeExceptionList"
    ]
    """<p>Lists the failures that cannot be retried.</p>"""
    next_token: NotRequired["capo_securitylake.types.next_token.NextToken"]
    """<p>Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.</p> <p>Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataLakeExceptionsResponse:
    out: ListDataLakeExceptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("exceptions") is not None:
        import capo_securitylake.types.data_lake_exception_list

        out["exceptions"] = (
            capo_securitylake.types.data_lake_exception_list._deserialize_json(
                data["exceptions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
