"""Generated from Smithy shape ``com.amazonaws.supportauthz#ListSupportPermitsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_supportauthz.types.next_token
    import capo_supportauthz.types.support_permit_summaries


class ListSupportPermitsOutput(TypedDict, closed=True):
    support_permits: (
        "capo_supportauthz.types.support_permit_summaries.SupportPermitSummaries"
    )
    """<p>The list of support permits.</p>"""
    next_token: NotRequired["capo_supportauthz.types.next_token.NextToken"]
    """<p>The token for the next page of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSupportPermitsOutput:
    out: ListSupportPermitsOutput = {}  # type: ignore[typeddict-item]
    if data.get("supportPermits") is not None:
        import capo_supportauthz.types.support_permit_summaries

        out["support_permits"] = (
            capo_supportauthz.types.support_permit_summaries._deserialize_json(
                data["supportPermits"]
            )
        )
    else:
        out["support_permits"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
