"""Generated from Smithy shape ``com.amazonaws.sesv2#DomainDeliverabilityCampaign``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.campaign_id
    import capo_sesv2.types.esps
    import capo_sesv2.types.identity
    import capo_sesv2.types.image_url
    import capo_sesv2.types.ip_list
    import capo_sesv2.types.percentage
    import capo_sesv2.types.subject
    import capo_sesv2.types.timestamp
    import capo_sesv2.types.volume


class DomainDeliverabilityCampaign(TypedDict, closed=True):
    campaign_id: NotRequired["capo_sesv2.types.campaign_id.CampaignId"]
    """<p>The unique identifier for the campaign. The Deliverability dashboard automatically generates and assigns this identifier to a campaign.</p>"""
    image_url: NotRequired["capo_sesv2.types.image_url.ImageUrl"]
    """<p>The URL of an image that contains a snapshot of the email message that was sent.</p>"""
    subject: NotRequired["capo_sesv2.types.subject.Subject"]
    """<p>The subject line, or title, of the email message.</p>"""
    from_address: NotRequired["capo_sesv2.types.identity.Identity"]
    """<p>The verified email address that the email message was sent from.</p>"""
    sending_ips: NotRequired["capo_sesv2.types.ip_list.IpList"]
    """<p>The IP addresses that were used to send the email message.</p>"""
    first_seen_date_time: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The first time when the email message was delivered to any recipient's inbox. This value can help you determine how long it took for a campaign to deliver an email message.</p>"""
    last_seen_date_time: NotRequired["capo_sesv2.types.timestamp.Timestamp"]
    """<p>The last time when the email message was delivered to any recipient's inbox. This value can help you determine how long it took for a campaign to deliver an email message.</p>"""
    inbox_count: NotRequired["capo_sesv2.types.volume.Volume"]
    """<p>The number of email messages that were delivered to recipients’ inboxes.</p>"""
    spam_count: NotRequired["capo_sesv2.types.volume.Volume"]
    """<p>The number of email messages that were delivered to recipients' spam or junk mail folders.</p>"""
    read_rate: NotRequired["capo_sesv2.types.percentage.Percentage"]
    """<p>The percentage of email messages that were opened by recipients. Due to technical limitations, this value only includes recipients who opened the message by using an email client that supports images.</p>"""
    delete_rate: NotRequired["capo_sesv2.types.percentage.Percentage"]
    """<p>The percentage of email messages that were deleted by recipients, without being opened first. Due to technical limitations, this value only includes recipients who opened the message by using an email client that supports images.</p>"""
    read_delete_rate: NotRequired["capo_sesv2.types.percentage.Percentage"]
    """<p>The percentage of email messages that were opened and then deleted by recipients. Due to technical limitations, this value only includes recipients who opened the message by using an email client that supports images.</p>"""
    projected_volume: NotRequired["capo_sesv2.types.volume.Volume"]
    """<p>The projected number of recipients that the email message was sent to.</p>"""
    esps: NotRequired["capo_sesv2.types.esps.Esps"]
    """<p>The major email providers who handled the email message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainDeliverabilityCampaign:
    out: DomainDeliverabilityCampaign = {}  # type: ignore[typeddict-item]
    if data.get("CampaignId") is not None:
        out["campaign_id"] = data["CampaignId"]
    if data.get("ImageUrl") is not None:
        out["image_url"] = data["ImageUrl"]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    if data.get("FromAddress") is not None:
        out["from_address"] = data["FromAddress"]
    if data.get("SendingIps") is not None:
        import capo_sesv2.types.ip_list

        out["sending_ips"] = capo_sesv2.types.ip_list._deserialize_json(
            data["SendingIps"]
        )
    if data.get("FirstSeenDateTime") is not None:
        import capo_sesv2.types.timestamp

        out["first_seen_date_time"] = capo_sesv2.types.timestamp._deserialize_json(
            data["FirstSeenDateTime"]
        )
    if data.get("LastSeenDateTime") is not None:
        import capo_sesv2.types.timestamp

        out["last_seen_date_time"] = capo_sesv2.types.timestamp._deserialize_json(
            data["LastSeenDateTime"]
        )
    if data.get("InboxCount") is not None:
        out["inbox_count"] = data["InboxCount"]
    if data.get("SpamCount") is not None:
        out["spam_count"] = data["SpamCount"]
    if data.get("ReadRate") is not None:
        out["read_rate"] = float(data["ReadRate"])
    if data.get("DeleteRate") is not None:
        out["delete_rate"] = float(data["DeleteRate"])
    if data.get("ReadDeleteRate") is not None:
        out["read_delete_rate"] = float(data["ReadDeleteRate"])
    if data.get("ProjectedVolume") is not None:
        out["projected_volume"] = data["ProjectedVolume"]
    if data.get("Esps") is not None:
        import capo_sesv2.types.esps

        out["esps"] = capo_sesv2.types.esps._deserialize_json(data["Esps"])
    return out
