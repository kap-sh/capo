"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#GetContactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.ssm_contacts_arn


class GetContactRequest(TypedDict, closed=True):
    contact_id: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The Amazon Resource Name (ARN) of the contact or escalation plan.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetContactRequest) -> dict:
    out: dict = {}
    out["ContactId"] = value["contact_id"]
    return out
