"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#GetRotationOverrideResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.date_time
    import capo_ssm_contacts.types.ssm_contacts_arn
    import capo_ssm_contacts.types.ssm_contacts_arn_list
    import capo_ssm_contacts.types.uuid


class GetRotationOverrideResult(TypedDict, closed=True):
    rotation_override_id: NotRequired["capo_ssm_contacts.types.uuid.Uuid"]
    """<p>The Amazon Resource Name (ARN) of the override to an on-call rotation.</p>"""
    rotation_arn: NotRequired["capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"]
    """<p>The Amazon Resource Name (ARN) of the on-call rotation that was overridden.</p>"""
    new_contact_ids: NotRequired[
        "capo_ssm_contacts.types.ssm_contacts_arn_list.SsmContactsArnList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the contacts assigned to the override of the on-call rotation.</p>"""
    start_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The date and time when the override goes into effect.</p>"""
    end_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The date and time when the override ends.</p>"""
    create_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The date and time when the override was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRotationOverrideResult:
    out: GetRotationOverrideResult = {}  # type: ignore[typeddict-item]
    if data.get("RotationOverrideId") is not None:
        out["rotation_override_id"] = data["RotationOverrideId"]
    if data.get("RotationArn") is not None:
        out["rotation_arn"] = data["RotationArn"]
    if data.get("NewContactIds") is not None:
        import capo_ssm_contacts.types.ssm_contacts_arn_list

        out["new_contact_ids"] = (
            capo_ssm_contacts.types.ssm_contacts_arn_list._deserialize_aws_json_1_1(
                data["NewContactIds"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["start_time"] = capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["end_time"] = capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("CreateTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["create_time"] = (
            capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
                data["CreateTime"]
            )
        )
    return out
