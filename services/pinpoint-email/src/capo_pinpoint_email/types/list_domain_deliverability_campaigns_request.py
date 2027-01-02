"""Generated from Smithy shape ``com.amazonaws.pinpointemail#ListDomainDeliverabilityCampaignsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.domain
    import capo_pinpoint_email.types.max_items
    import capo_pinpoint_email.types.next_token
    import capo_pinpoint_email.types.timestamp


class ListDomainDeliverabilityCampaignsRequest(TypedDict, closed=True):
    start_date: "capo_pinpoint_email.types.timestamp.Timestamp"
    """<p>The first day, in Unix time format, that you want to obtain deliverability data for.</p>"""
    end_date: "capo_pinpoint_email.types.timestamp.Timestamp"
    """<p>The last day, in Unix time format, that you want to obtain deliverability data for. This value has to be less than or equal to 30 days after the value of the <code>StartDate</code> parameter.</p>"""
    subscribed_domain: "capo_pinpoint_email.types.domain.Domain"
    """<p>The domain to obtain deliverability data for.</p>"""
    next_token: NotRequired["capo_pinpoint_email.types.next_token.NextToken"]
    """<p>A token that’s returned from a previous call to the <code>ListDomainDeliverabilityCampaigns</code> operation. This token indicates the position of a campaign in the list of campaigns.</p>"""
    page_size: NotRequired["capo_pinpoint_email.types.max_items.MaxItems"]
    """<p>The maximum number of results to include in response to a single call to the <code>ListDomainDeliverabilityCampaigns</code> operation. If the number of results is larger than the number that you specify in this parameter, the response includes a <code>NextToken</code> element, which you can use to obtain additional results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListDomainDeliverabilityCampaignsRequest) -> dict:
    out: dict = {}
    return out
