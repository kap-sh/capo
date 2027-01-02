"""Generated from Smithy shape ``com.amazonaws.pinpointemail#PlacementStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.percentage


class PlacementStatistics(TypedDict, closed=True):
    inbox_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of emails that arrived in recipients' inboxes during the predictive inbox placement test.</p>"""
    spam_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of emails that arrived in recipients' spam or junk mail folders during the predictive inbox placement test.</p>"""
    missing_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of emails that didn't arrive in recipients' inboxes at all during the predictive inbox placement test.</p>"""
    spf_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of emails that were authenticated by using Sender Policy Framework (SPF) during the predictive inbox placement test.</p>"""
    dkim_percentage: NotRequired["capo_pinpoint_email.types.percentage.Percentage"]
    """<p>The percentage of emails that were authenticated by using DomainKeys Identified Mail (DKIM) during the predictive inbox placement test.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PlacementStatistics:
    out: PlacementStatistics = {}  # type: ignore[typeddict-item]
    if data.get("InboxPercentage") is not None:
        out["inbox_percentage"] = float(data["InboxPercentage"])
    if data.get("SpamPercentage") is not None:
        out["spam_percentage"] = float(data["SpamPercentage"])
    if data.get("MissingPercentage") is not None:
        out["missing_percentage"] = float(data["MissingPercentage"])
    if data.get("SpfPercentage") is not None:
        out["spf_percentage"] = float(data["SpfPercentage"])
    if data.get("DkimPercentage") is not None:
        out["dkim_percentage"] = float(data["DkimPercentage"])
    return out
