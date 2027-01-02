"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListPreviewRotationShiftsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.date_time
    import capo_ssm_contacts.types.max_results
    import capo_ssm_contacts.types.override_list
    import capo_ssm_contacts.types.pagination_token
    import capo_ssm_contacts.types.recurrence_settings
    import capo_ssm_contacts.types.rotation_preview_member_list
    import capo_ssm_contacts.types.time_zone_id


class ListPreviewRotationShiftsRequest(TypedDict, closed=True):
    rotation_start_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>The date and time a rotation would begin. The first shift is calculated from this date and time.</p>"""
    start_time: NotRequired["capo_ssm_contacts.types.date_time.DateTime"]
    """<p>Used to filter the range of calculated shifts before sending the response back to the user. </p>"""
    end_time: "capo_ssm_contacts.types.date_time.DateTime"
    """<p>The date and time a rotation shift would end.</p>"""
    members: (
        "capo_ssm_contacts.types.rotation_preview_member_list.RotationPreviewMemberList"
    )
    """<p>The contacts that would be assigned to a rotation.</p>"""
    time_zone_id: "capo_ssm_contacts.types.time_zone_id.TimeZoneId"
    """<p>The time zone the rotation’s activity would be based on, in Internet Assigned Numbers Authority (IANA) format. For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". </p>"""
    recurrence: "capo_ssm_contacts.types.recurrence_settings.RecurrenceSettings"
    """<p>Information about how long a rotation would last before restarting at the beginning of the shift order.</p>"""
    overrides: NotRequired["capo_ssm_contacts.types.override_list.OverrideList"]
    """<p>Information about changes that would be made in a rotation override.</p>"""
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>A token to start the list. This token is used to get the next set of results.</p>"""
    max_results: NotRequired["capo_ssm_contacts.types.max_results.MaxResults"]
    """<p>The maximum number of items to return for this call. The call also returns a token that can be specified in a subsequent call to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListPreviewRotationShiftsRequest) -> dict:
    out: dict = {}
    if "rotation_start_time" in value:
        import capo_ssm_contacts.types.date_time

        out["RotationStartTime"] = (
            capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
                value["rotation_start_time"]
            )
        )
    if "start_time" in value:
        import capo_ssm_contacts.types.date_time

        out["StartTime"] = capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
            value["start_time"]
        )
    import capo_ssm_contacts.types.date_time

    out["EndTime"] = capo_ssm_contacts.types.date_time._serialize_aws_json_1_1(
        value["end_time"]
    )
    import capo_ssm_contacts.types.rotation_preview_member_list

    out["Members"] = (
        capo_ssm_contacts.types.rotation_preview_member_list._serialize_aws_json_1_1(
            value["members"]
        )
    )
    out["TimeZoneId"] = value["time_zone_id"]
    import capo_ssm_contacts.types.recurrence_settings

    out["Recurrence"] = (
        capo_ssm_contacts.types.recurrence_settings._serialize_aws_json_1_1(
            value["recurrence"]
        )
    )
    if "overrides" in value:
        import capo_ssm_contacts.types.override_list

        out["Overrides"] = (
            capo_ssm_contacts.types.override_list._serialize_aws_json_1_1(
                value["overrides"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
