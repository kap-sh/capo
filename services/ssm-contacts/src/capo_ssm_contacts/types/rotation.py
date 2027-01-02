"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#Rotation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.date_time
    import capo_ssm_contacts.types.recurrence_settings
    import capo_ssm_contacts.types.rotation_name
    import capo_ssm_contacts.types.ssm_contacts_arn
    import capo_ssm_contacts.types.ssm_contacts_arn_list
    import capo_ssm_contacts.types.time_zone_id


class Rotation(TypedDict, closed=True):
    rotation_arn: "capo_ssm_contacts.types.ssm_contacts_arn.SsmContactsArn"
    """<p>The Amazon Resource Name (ARN) of the rotation.</p>"""
    name: "capo_ssm_contacts.types.rotation_name.RotationName"
    """<p>The name of the rotation.</p>"""
    contact_ids: NotRequired[
        "capo_ssm_contacts.types.ssm_contacts_arn_list.SsmContactsArnList"
    ]
    """<p>The Amazon Resource Names (ARNs) of the contacts assigned to the rotation team.</p>"""
    start_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The date and time the rotation becomes active.</p>"""
    time_zone_id: NotRequired["capo_ssm_contacts.types.time_zone_id.TimeZoneId"]
    """<p>The time zone the rotation’s activity is based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". </p>"""
    recurrence: NotRequired[
        "capo_ssm_contacts.types.recurrence_settings.RecurrenceSettings"
    ]
    """<p>Information about when an on-call rotation is in effect and how long the rotation period lasts.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Rotation:
    out: Rotation = {}  # type: ignore[typeddict-item]
    if data.get("RotationArn") is not None:
        out["rotation_arn"] = data["RotationArn"]
    else:
        out["rotation_arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("ContactIds") is not None:
        import capo_ssm_contacts.types.ssm_contacts_arn_list

        out["contact_ids"] = (
            capo_ssm_contacts.types.ssm_contacts_arn_list._deserialize_aws_json_1_1(
                data["ContactIds"]
            )
        )
    if data.get("StartTime") is not None:
        import capo_ssm_contacts.types.date_time

        out["start_time"] = capo_ssm_contacts.types.date_time._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("TimeZoneId") is not None:
        out["time_zone_id"] = data["TimeZoneId"]
    if data.get("Recurrence") is not None:
        import capo_ssm_contacts.types.recurrence_settings

        out["recurrence"] = (
            capo_ssm_contacts.types.recurrence_settings._deserialize_aws_json_1_1(
                data["Recurrence"]
            )
        )
    return out
