"""Generated from Smithy shape ``com.amazonaws.datazone#UpdateUserProfileOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.user_profile_details
    import capo_datazone.types.user_profile_id
    import capo_datazone.types.user_profile_status
    import capo_datazone.types.user_profile_type


class UpdateUserProfileOutput(TypedDict, closed=True):
    domain_id: NotRequired["capo_datazone.types.domain_id.DomainId"]
    """<p>The identifier of the Amazon DataZone domain in which a user profile is updated.</p>"""
    id: NotRequired["capo_datazone.types.user_profile_id.UserProfileId"]
    """<p>The identifier of the user profile.</p>"""
    type: NotRequired["capo_datazone.types.user_profile_type.UserProfileType"]
    """<p>The type of the user profile.</p>"""
    status: NotRequired["capo_datazone.types.user_profile_status.UserProfileStatus"]
    """<p>The status of the user profile.</p>"""
    details: NotRequired["capo_datazone.types.user_profile_details.UserProfileDetails"]
    """<p>The results of the UpdateUserProfile action.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateUserProfileOutput:
    out: UpdateUserProfileOutput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("type") is not None:
        import capo_datazone.types.user_profile_type

        out["type"] = capo_datazone.types.user_profile_type._deserialize_json(
            data["type"]
        )
    if data.get("status") is not None:
        import capo_datazone.types.user_profile_status

        out["status"] = capo_datazone.types.user_profile_status._deserialize_json(
            data["status"]
        )
    if data.get("details") is not None:
        import capo_datazone.types.user_profile_details

        out["details"] = capo_datazone.types.user_profile_details._deserialize_json(
            data["details"]
        )
    return out


def _redact_sensitive(value: UpdateUserProfileOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "details" in value:
        import capo_datazone.types.user_profile_details

        out["details"] = capo_datazone.types.user_profile_details._redact_sensitive(
            value["details"]
        )
    return out
