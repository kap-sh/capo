"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteWebExperienceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.web_experience_id


class DeleteWebExperienceRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application linked to the Amazon Q Business web experience.</p>"""
    web_experience_id: "capo_qbusiness.types.web_experience_id.WebExperienceId"
    """<p>The identifier of the Amazon Q Business web experience being deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteWebExperienceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteWebExperienceRequest:
    out: DeleteWebExperienceRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("webExperienceId") is not None:
        out["web_experience_id"] = data["webExperienceId"]
    else:
        out["web_experience_id"] = ""
    return out
