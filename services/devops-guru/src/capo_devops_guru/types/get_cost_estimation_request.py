"""Generated from Smithy shape ``com.amazonaws.devopsguru#GetCostEstimationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.uuid_next_token


class GetCostEstimationRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_devops_guru.types.uuid_next_token.UuidNextToken"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If this value is null, it retrieves the first page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCostEstimationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCostEstimationRequest:
    out: GetCostEstimationRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
