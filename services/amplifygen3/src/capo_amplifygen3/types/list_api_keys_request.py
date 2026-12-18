"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListApiKeysRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_status
    import capo_amplifygen3.types.branch_arn
    import capo_amplifygen3.types.max_results
    import capo_amplifygen3.types.next_token


class ListApiKeysRequest(TypedDict, closed=True):
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch to list the API keys for.</p>"""
    status: NotRequired["capo_amplifygen3.types.api_key_status.ApiKeyStatus"]
    """<p>The status to filter by. If you specify a status, the response includes only the keys that have that status. If you omit this, the response includes keys in every status.</p>"""
    max_results: NotRequired["capo_amplifygen3.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in a single response.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListApiKeysRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListApiKeysRequest:
    out: ListApiKeysRequest = {}  # type: ignore[typeddict-item]
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    if data.get("Status") is not None:
        import capo_amplifygen3.types.api_key_status

        out["status"] = capo_amplifygen3.types.api_key_status.deserialize_json(
            data["Status"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
