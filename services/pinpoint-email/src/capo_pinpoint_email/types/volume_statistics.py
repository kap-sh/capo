"""Generated from Smithy shape ``com.amazonaws.pinpointemail#VolumeStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.volume


class VolumeStatistics(TypedDict, closed=True):
    inbox_raw_count: NotRequired["capo_pinpoint_email.types.volume.Volume"]
    """<p>The total number of emails that arrived in recipients' inboxes.</p>"""
    spam_raw_count: NotRequired["capo_pinpoint_email.types.volume.Volume"]
    """<p>The total number of emails that arrived in recipients' spam or junk mail folders.</p>"""
    projected_inbox: NotRequired["capo_pinpoint_email.types.volume.Volume"]
    """<p>An estimate of the percentage of emails sent from the current domain that will arrive in recipients' inboxes.</p>"""
    projected_spam: NotRequired["capo_pinpoint_email.types.volume.Volume"]
    """<p>An estimate of the percentage of emails sent from the current domain that will arrive in recipients' spam or junk mail folders.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VolumeStatistics:
    out: VolumeStatistics = {}  # type: ignore[typeddict-item]
    if data.get("InboxRawCount") is not None:
        out["inbox_raw_count"] = data["InboxRawCount"]
    if data.get("SpamRawCount") is not None:
        out["spam_raw_count"] = data["SpamRawCount"]
    if data.get("ProjectedInbox") is not None:
        out["projected_inbox"] = data["ProjectedInbox"]
    if data.get("ProjectedSpam") is not None:
        out["projected_spam"] = data["ProjectedSpam"]
    return out
