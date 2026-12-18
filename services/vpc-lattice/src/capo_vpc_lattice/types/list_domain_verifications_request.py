"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListDomainVerificationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_vpc_lattice.types.max_results
    import capo_vpc_lattice.types.next_token


class ListDomainVerificationsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_vpc_lattice.types.max_results.MaxResults"]
    """<p> The maximum number of results to return. </p>"""
    next_token: NotRequired["capo_vpc_lattice.types.next_token.NextToken"]
    """<p> A pagination token for the next page of results. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDomainVerificationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDomainVerificationsRequest:
    out: ListDomainVerificationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
