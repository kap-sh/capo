"""Generated from Smithy shape ``com.amazonaws.continuum#ListPackageDecisionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.next_token


class ListPackageDecisionsRequest(TypedDict, closed=True):
    completed_after: NotRequired["datetime.datetime"]
    """<p>Only return decisions completed at or after this time.</p>"""
    completed_before: NotRequired["datetime.datetime"]
    """<p>Only return decisions completed before this time.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of decisions to return, from 1 to 100.</p>"""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """<p>The token returned by a previous call, to get the next page of decisions.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPackageDecisionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPackageDecisionsRequest:
    out: ListPackageDecisionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("completedAfter") is not None:
        import capo_continuum.types._prelude.timestamp

        out["completed_after"] = (
            capo_continuum.types._prelude.timestamp.deserialize_json(
                data["completedAfter"]
            )
        )
    if data.get("completedBefore") is not None:
        import capo_continuum.types._prelude.timestamp

        out["completed_before"] = (
            capo_continuum.types._prelude.timestamp.deserialize_json(
                data["completedBefore"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
