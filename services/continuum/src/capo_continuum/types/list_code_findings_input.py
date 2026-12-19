"""Generated from Smithy shape ``com.amazonaws.continuum#ListCodeFindingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token


class ListCodeFindingsInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    max_results: NotRequired["capo_continuum.types.max_results.MaxResults"]
    """The maximum number of results to return in a single call."""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """A pagination token returned by a previous call. Set to null for the first request; use the returned token for subsequent calls."""


# --- restJson1 ser/de ---
def serialize_json(value: ListCodeFindingsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCodeFindingsInput:
    out: ListCodeFindingsInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
