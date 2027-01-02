"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#CreateRotationOverrideRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.date_time
    import capo_ssm_contacts.types.idempotency_token
    import capo_ssm_contacts.types.rotation_override_contacts_arn_list
    import capo_ssm_contacts.types.ssm_contacts_arn


class CreateRotationOverrideRequest(TypedDict, closed=True):
    rotation_id: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The Amazon Resource Name (ARN) of the rotation to create an override for.</p>"""
    new_contact_ids: "capo_ssm_contacts.types.rotation_override_contacts_arn_list.RotationOverrideContactsArnList"
    """<p>The Amazon Resource Names (ARNs) of the contacts to replace those in the current on-call rotation with.</p> <p>If you want to include any current team members in the override shift, you must include their ARNs in the new contact ID list.</p>"""
    start_time: "capo_ssm_contacts.types.date_time.DateTime"
    """<p>The date and time when the override goes into effect.</p>"""
    end_time: "capo_ssm_contacts.types.date_time.DateTime"
    """<p>The date and time when the override ends.</p>"""
    idempotency_token: NotRequired[
        "capo_ssm_contacts.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A token that ensures that the operation is called only once with the specified details.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateRotationOverrideRequest) -> dict:
    out: dict = {}
    out["RotationId"] = value["rotation_id"]
    import capo_ssm_contacts.types.rotation_override_contacts_arn_list

    out["NewContactIds"] = (
        capo_ssm_contacts.types.rotation_override_contacts_arn_list._serialize_aws_json_1_1(
            value["new_contact_ids"]
        )
    )
    import capo_ssm_contacts.types.date_time

    out["StartTime"] = capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
        value["start_time"]
    )
    import capo_ssm_contacts.types.date_time

    out["EndTime"] = capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
        value["end_time"]
    )
    if "idempotency_token" in value:
        out["IdempotencyToken"] = value["idempotency_token"]
    return out
