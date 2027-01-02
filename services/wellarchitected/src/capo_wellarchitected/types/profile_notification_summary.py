"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ProfileNotificationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.profile_arn
    import capo_wellarchitected.types.profile_name
    import capo_wellarchitected.types.profile_notification_type
    import capo_wellarchitected.types.profile_version
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_name


class ProfileNotificationSummary(TypedDict, closed=True):
    current_profile_version: NotRequired[
        "capo_wellarchitected.types.profile_version.ProfileVersion"
    ]
    """<p>The current profile version.</p>"""
    latest_profile_version: NotRequired[
        "capo_wellarchitected.types.profile_version.ProfileVersion"
    ]
    """<p>The latest profile version.</p>"""
    type: NotRequired[
        "capo_wellarchitected.types.profile_notification_type.ProfileNotificationType"
    ]
    """<p>Type of notification.</p>"""
    profile_arn: NotRequired["capo_wellarchitected.types.profile_arn.ProfileArn"]
    """<p>The profile ARN.</p>"""
    profile_name: NotRequired["capo_wellarchitected.types.profile_name.ProfileName"]
    """<p>The profile name.</p>"""
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_name: NotRequired["capo_wellarchitected.types.workload_name.WorkloadName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProfileNotificationSummary:
    out: ProfileNotificationSummary = {}  # type: ignore[typeddict-item]
    if data.get("CurrentProfileVersion") is not None:
        out["current_profile_version"] = data["CurrentProfileVersion"]
    if data.get("LatestProfileVersion") is not None:
        out["latest_profile_version"] = data["LatestProfileVersion"]
    if data.get("Type") is not None:
        import capo_wellarchitected.types.profile_notification_type

        out["type"] = (
            capo_wellarchitected.types.profile_notification_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("ProfileArn") is not None:
        out["profile_arn"] = data["ProfileArn"]
    if data.get("ProfileName") is not None:
        out["profile_name"] = data["ProfileName"]
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadName") is not None:
        out["workload_name"] = data["WorkloadName"]
    return out
