"""Generated from Smithy shape ``com.amazonaws.datazone#GetUserProfileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.user_identifier
    import capo_datazone.types.user_profile_type


class GetUserProfileInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>the ID of the Amazon DataZone domain the data portal of which you want to get.</p>"""
    user_identifier: "capo_datazone.types.user_identifier.UserIdentifier"
    """<p>The identifier of the user for which you want to get the user profile.</p>"""
    type: NotRequired["capo_datazone.types.user_profile_type.UserProfileType"]
    """<p>The type of the user profile.</p>"""
    session_name: NotRequired["str"]
    """<p>The session name for IAM role sessions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetUserProfileInput) -> dict:
    out: dict = {}
    return out
