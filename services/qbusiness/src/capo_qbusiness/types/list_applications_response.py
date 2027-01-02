"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.applications
    import capo_qbusiness.types.next_token


class ListApplicationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token. You can use this token in a subsequent request to retrieve the next set of applications.</p>"""
    applications: NotRequired["capo_qbusiness.types.applications.Applications"]
    """<p>An array of summary information on the configuration of one or more Amazon Q Business applications.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationsResponse:
    out: ListApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("applications") is not None:
        import capo_qbusiness.types.applications

        out["applications"] = capo_qbusiness.types.applications._deserialize_json(
            data["applications"]
        )
    return out
