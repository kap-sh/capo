"""Generated from Smithy shape ``com.amazonaws.qbusiness#CreateWebExperienceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.web_experience_arn
    import capo_qbusiness.types.web_experience_id


class CreateWebExperienceResponse(TypedDict, closed=True):
    web_experience_id: NotRequired[
        "capo_qbusiness.types.web_experience_id.WebExperienceId"
    ]
    """<p>The identifier of the Amazon Q Business web experience.</p>"""
    web_experience_arn: NotRequired[
        "capo_qbusiness.types.web_experience_arn.WebExperienceArn"
    ]
    """<p> The Amazon Resource Name (ARN) of an Amazon Q Business web experience.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateWebExperienceResponse:
    out: CreateWebExperienceResponse = {}  # type: ignore[typeddict-item]
    if data.get("webExperienceId") is not None:
        out["web_experience_id"] = data["webExperienceId"]
    if data.get("webExperienceArn") is not None:
        out["web_experience_arn"] = data["webExperienceArn"]
    return out
