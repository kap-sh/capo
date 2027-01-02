"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#PreviewOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.date_time
    import capo_ssm_contacts.types.rotation_override_preview_member_list


class PreviewOverride(TypedDict, closed=True):
    new_members: NotRequired[
        "capo_ssm_contacts.types.rotation_override_preview_member_list.RotationOverridePreviewMemberList"
    ]
    """<p>Information about contacts to add to an on-call rotation override.</p>"""
    start_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>Information about the time a rotation override would begin.</p>"""
    end_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>Information about the time a rotation override would end.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PreviewOverride) -> dict:
    out: dict = {}
    if "new_members" in value:
        import capo_ssm_contacts.types.rotation_override_preview_member_list

        out["NewMembers"] = (
            capo_ssm_contacts.types.rotation_override_preview_member_list._serialize_aws_json_1_1(
                value["new_members"]
            )
        )
    if "start_time" in value:
        import capo_ssm_contacts.types.date_time

        out["StartTime"] = capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_ssm_contacts.types.date_time

        out["EndTime"] = capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
            value["end_time"]
        )
    return out
