"""Generated from Smithy shape ``com.amazonaws.shield#AssociateProactiveEngagementDetailsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.emergency_contact_list


class AssociateProactiveEngagementDetailsRequest(TypedDict, closed=True):
    emergency_contact_list: (
        "capo_shield.types.emergency_contact_list.EmergencyContactList"
    )
    """<p>A list of email addresses and phone numbers that the Shield Response Team (SRT) can use to contact you for escalations to the SRT and to initiate proactive customer support. </p> <p>To enable proactive engagement, the contact list must include at least one phone number.</p> <note> <p>The contacts that you provide here replace any contacts that were already defined. If you already have contacts defined and want to use them, retrieve the list using <code>DescribeEmergencyContactSettings</code> and then provide it here. </p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateProactiveEngagementDetailsRequest) -> dict:
    out: dict = {}
    import capo_shield.types.emergency_contact_list

    out["EmergencyContactList"] = (
        capo_shield.types.emergency_contact_list._serialize_aws_json_1_1(
            value["emergency_contact_list"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssociateProactiveEngagementDetailsRequest) -> dict:
    out: dict = {}
    import capo_shield.types.emergency_contact_list

    out["EmergencyContactList"] = (
        capo_shield.types.emergency_contact_list._serialize_cbor(
            value["emergency_contact_list"]
        )
    )
    return out
