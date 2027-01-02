"""Generated from Smithy shape ``com.amazonaws.supportauthz#ListSupportPermitRequestsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supportauthz.types.next_token
    import capo_supportauthz.types.support_permit_requests


class ListSupportPermitRequestsOutput(TypedDict, closed=True):
    support_permit_requests: (
        "capo_supportauthz.types.support_permit_requests.SupportPermitRequests"
    )
    """<p>The list of permit requests.</p>"""
    next_token: NotRequired["capo_supportauthz.types.next_token.NextToken"]
    """<p>The token for the next page of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSupportPermitRequestsOutput:
    out: ListSupportPermitRequestsOutput = {}  # type: ignore[typeddict-item]
    if data.get("supportPermitRequests") is not None:
        import capo_supportauthz.types.support_permit_requests

        out["support_permit_requests"] = (
            capo_supportauthz.types.support_permit_requests._deserialize_json(
                data["supportPermitRequests"]
            )
        )
    else:
        out["support_permit_requests"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
