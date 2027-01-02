"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.string


class GetUserRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the application connected to the user.</p>"""
    user_id: "capo_qbusiness.types.string.String"
    """<p>The user email address attached to the user.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetUserRequest) -> dict:
    out: dict = {}
    return out
