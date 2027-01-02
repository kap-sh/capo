"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#Page``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.date_time
    import capo_ssm_contacts.types.incident_id
    import capo_ssm_contacts.types.sender
    import capo_ssm_contacts.types.ssm_contacts_arn


class Page(TypedDict, closed=True):
    page_arn: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The Amazon Resource Name (ARN) of the page to the contact channel.</p>"""
    engagement_arn: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The ARN of the engagement that this page is part of.</p>"""
    contact_arn: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The ARN of the contact that Incident Manager is engaging.</p>"""
    sender: "capo_ssm_contacts.types.sender.Sender"
    """<p>The user that started the engagement.</p>"""
    incident_id: NotRequired["capo_ssm_contacts.types.incident_id.IncidentId"]
    """<p>The ARN of the incident that's engaging the contact channel.</p>"""
    sent_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The time that Incident Manager engaged the contact channel.</p>"""
    delivery_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The time the message was delivered to the contact channel.</p>"""
    read_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The time that the contact channel acknowledged engagement.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Page:
    out: Page = {}  # type: ignore[typeddict-item]
    if data.get("PageArn") is not None:
        out["page_arn"] = data["PageArn"]
    else:
        out["page_arn"] = ""
    if data.get("EngagementArn") is not None:
        out["engagement_arn"] = data["EngagementArn"]
    else:
        out["engagement_arn"] = ""
    if data.get("ContactArn") is not None:
        out["contact_arn"] = data["ContactArn"]
    else:
        out["contact_arn"] = ""
    if data.get("Sender") is not None:
        out["sender"] = data["Sender"]
    else:
        out["sender"] = ""
    if data.get("IncidentId") is not None:
        out["incident_id"] = data["IncidentId"]
    if data.get("SentTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["sent_time"] = capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
            data["SentTime"]
        )
    if data.get("DeliveryTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["delivery_time"] = (
            capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
                data["DeliveryTime"]
            )
        )
    if data.get("ReadTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["read_time"] = capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
            data["ReadTime"]
        )
    return out
