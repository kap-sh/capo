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
def serialize_json(value: GetUserProfileInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetUserProfileInput:
    out: GetUserProfileInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("userIdentifier") is not None:
        out["user_identifier"] = data["userIdentifier"]
    else:
        out["user_identifier"] = ""
    if data.get("type") is not None:
        import capo_datazone.types.user_profile_type

        out["type"] = capo_datazone.types.user_profile_type.deserialize_json(
            data["type"]
        )
    if data.get("sessionName") is not None:
        out["session_name"] = data["sessionName"]
    return out
