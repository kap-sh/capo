"""Generated from Smithy shape ``com.amazonaws.mwaa#ListEnvironmentsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mwaa.types.next_token


class ListEnvironmentsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_mwaa.types.next_token.NextToken"]
    """<p>Retrieves the next page of the results.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to retrieve per page. For example, <code>5</code> environments per page.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEnvironmentsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListEnvironmentsInput:
    out: ListEnvironmentsInput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
