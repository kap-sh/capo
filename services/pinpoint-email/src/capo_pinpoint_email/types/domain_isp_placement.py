"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DomainIspPlacement``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.isp_name
    import capo_pinpoint_email.types.percentage
    import capo_pinpoint_email.types.volume


class DomainIspPlacement(TypedDict, closed=True):
    isp_name: NotRequired["capo_pinpoint_email.types.isp_name.IspName"]
    """<p>The name of the email provider that the inbox placement data applies to.</p>"""
    inbox_raw_count: NotRequired["capo_pinpoint_email.types.volume.Volume"]
    """<p>The total number of messages that were sent from the selected domain to the specified email provider that arrived in recipients' inboxes.</p>"""
    spam_raw_count: NotRequired["capo_pinpoint_email.types.volume.Volume"]
    """<p>The total number of messages that were sent from the selected domain to the specified email provider that arrived in recipients' spam or junk mail folders.</p>"""
    inbox_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of messages that were sent from the selected domain to the specified email provider that arrived in recipients' inboxes.</p>"""
    spam_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of messages that were sent from the selected domain to the specified email provider that arrived in recipients' spam or junk mail folders.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainIspPlacement:
    out: DomainIspPlacement = {}  # type: ignore[typeddict-item]
    if data.get("IspName") is not None:
        out["isp_name"] = data["IspName"]
    if data.get("InboxRawCount") is not None:
        out["inbox_raw_count"] = data["InboxRawCount"]
    if data.get("SpamRawCount") is not None:
        out["spam_raw_count"] = data["SpamRawCount"]
    if data.get("InboxPercentage") is not None:
        out["inbox_percentage"] = float(data["InboxPercentage"])
    if data.get("SpamPercentage") is not None:
        out["spam_percentage"] = float(data["SpamPercentage"])
    return out
