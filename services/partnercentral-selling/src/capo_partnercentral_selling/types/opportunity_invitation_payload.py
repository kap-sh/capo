"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunityInvitationPayload``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_partnercentral_selling.errors import DeserializationError

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_customer
    import capo_partnercentral_selling.types.opportunity_type
    import capo_partnercentral_selling.types.project_details
    import capo_partnercentral_selling.types.receiver_responsibility_list
    import capo_partnercentral_selling.types.sender_contact_list


class OpportunityInvitationPayload(TypedDict, closed=True):
    sender_contacts: NotRequired[
        "capo_partnercentral_selling.types.sender_contact_list.SenderContactList"
    ]
    """<p>Represents the contact details of the AWS representatives involved in sending the Engagement Invitation. These contacts are opportunity stakeholders.</p>"""
    receiver_responsibilities: "capo_partnercentral_selling.types.receiver_responsibility_list.ReceiverResponsibilityList"
    """<p>Outlines the responsibilities or expectations of the receiver in the context of the invitation.</p>"""
    customer: "capo_partnercentral_selling.types.engagement_customer.EngagementCustomer"
    """<p>Contains information about the customer related to the opportunity in the Engagement Invitation. This data helps partners understand the customer’s profile and requirements.</p>"""
    project: "capo_partnercentral_selling.types.project_details.ProjectDetails"
    """<p>Describes the project details associated with the opportunity, including the customer’s needs and the scope of work expected to be performed.</p>"""
    opportunity_type: NotRequired[
        "capo_partnercentral_selling.types.opportunity_type.OpportunityType"
    ]
    """<p>The type of the opportunity being shared. The sender of the invitation sets it. Valid values:</p> <ul> <li> <p> <code>Net New Business</code>: A new business opportunity with a potential customer that's not previously engaged with your solutions or services.</p> </li> <li> <p> <code>Flat Renewal</code>: An opportunity to renew an existing contract or subscription with a current customer, ensuring continuity of service.</p> </li> <li> <p> <code>Expansion</code>: An opportunity to expand the scope of an existing contract or subscription, either by adding new services or increasing the volume of existing services for a current customer.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OpportunityInvitationPayload) -> dict:
    out: dict = {}
    if "sender_contacts" in value:
        import capo_partnercentral_selling.types.sender_contact_list

        out["SenderContacts"] = (
            capo_partnercentral_selling.types.sender_contact_list._serialize_aws_json_1_0(
                value["sender_contacts"]
            )
        )
    import capo_partnercentral_selling.types.receiver_responsibility_list

    out["ReceiverResponsibilities"] = (
        capo_partnercentral_selling.types.receiver_responsibility_list._serialize_aws_json_1_0(
            value["receiver_responsibilities"]
        )
    )
    import capo_partnercentral_selling.types.engagement_customer

    out["Customer"] = (
        capo_partnercentral_selling.types.engagement_customer._serialize_aws_json_1_0(
            value["customer"]
        )
    )
    import capo_partnercentral_selling.types.project_details

    out["Project"] = (
        capo_partnercentral_selling.types.project_details._serialize_aws_json_1_0(
            value["project"]
        )
    )
    if "opportunity_type" in value:
        import capo_partnercentral_selling.types.opportunity_type

        out["OpportunityType"] = (
            capo_partnercentral_selling.types.opportunity_type._serialize_aws_json_1_0(
                value["opportunity_type"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> OpportunityInvitationPayload:
    out: OpportunityInvitationPayload = {}  # type: ignore[typeddict-item]
    if data.get("SenderContacts") is not None:
        import capo_partnercentral_selling.types.sender_contact_list

        out["sender_contacts"] = (
            capo_partnercentral_selling.types.sender_contact_list._deserialize_aws_json_1_0(
                data["SenderContacts"]
            )
        )
    if data.get("ReceiverResponsibilities") is not None:
        import capo_partnercentral_selling.types.receiver_responsibility_list

        out["receiver_responsibilities"] = (
            capo_partnercentral_selling.types.receiver_responsibility_list._deserialize_aws_json_1_0(
                data["ReceiverResponsibilities"]
            )
        )
    else:
        out["receiver_responsibilities"] = []
    if data.get("Customer") is not None:
        import capo_partnercentral_selling.types.engagement_customer

        out["customer"] = (
            capo_partnercentral_selling.types.engagement_customer._deserialize_aws_json_1_0(
                data["Customer"]
            )
        )
    else:
        raise DeserializationError("OpportunityInvitationPayload.customer required")
    if data.get("Project") is not None:
        import capo_partnercentral_selling.types.project_details

        out["project"] = (
            capo_partnercentral_selling.types.project_details._deserialize_aws_json_1_0(
                data["Project"]
            )
        )
    else:
        raise DeserializationError("OpportunityInvitationPayload.project required")
    if data.get("OpportunityType") is not None:
        import capo_partnercentral_selling.types.opportunity_type

        out["opportunity_type"] = (
            capo_partnercentral_selling.types.opportunity_type._deserialize_aws_json_1_0(
                data["OpportunityType"]
            )
        )
    return out


def _redact_sensitive(value: OpportunityInvitationPayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sender_contacts" in value:
        import capo_partnercentral_selling.types.sender_contact_list

        out["sender_contacts"] = (
            capo_partnercentral_selling.types.sender_contact_list._redact_sensitive(
                value["sender_contacts"]
            )
        )
    if "customer" in value:
        import capo_partnercentral_selling.types.engagement_customer

        out["customer"] = (
            capo_partnercentral_selling.types.engagement_customer._redact_sensitive(
                value["customer"]
            )
        )
    if "project" in value:
        import capo_partnercentral_selling.types.project_details

        out["project"] = (
            capo_partnercentral_selling.types.project_details._redact_sensitive(
                value["project"]
            )
        )
    return out
