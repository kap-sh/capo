"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxUserRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.id_type
    import capo_finspace.types.kx_user_name_string


class GetKxUserRequest(TypedDict, closed=True):
    user_name: "capo_finspace.types.kx_user_name_string.KxUserNameString"
    """<p>A unique identifier for the user.</p>"""
    environment_id: "capo_finspace.types.id_type.IdType"
    """<p>A unique identifier for the kdb environment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetKxUserRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetKxUserRequest:
    out: GetKxUserRequest = {}  # type: ignore[typeddict-item]
    if data.get("userName") is not None:
        out["user_name"] = data["userName"]
    else:
        out["user_name"] = ""
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    return out
