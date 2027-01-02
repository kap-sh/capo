"""Generated from Smithy shape ``com.amazonaws.qbusiness#WebExperience``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.timestamp
    import capo_qbusiness.types.url
    import capo_qbusiness.types.web_experience_id
    import capo_qbusiness.types.web_experience_status


class WebExperience(TypedDict, closed=True):
    web_experience_id: NotRequired[
        "capo_qbusiness.types.web_experience_id.WebExperienceId"
    ]
    """<p>The identifier of your Amazon Q Business web experience.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the Amazon Q Business application was last updated.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when your Amazon Q Business web experience was updated.</p>"""
    default_endpoint: NotRequired["capo_qbusiness.types.url.Url"]
    """<p>The endpoint URLs for your Amazon Q Business web experience. The URLs are unique and fully hosted by Amazon Web Services.</p>"""
    status: NotRequired[
        "capo_qbusiness.types.web_experience_status.WebExperienceStatus"
    ]
    """<p>The status of your Amazon Q Business web experience.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WebExperience:
    out: WebExperience = {}  # type: ignore[typeddict-item]
    if data.get("webExperienceId") is not None:
        out["web_experience_id"] = data["webExperienceId"]
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("defaultEndpoint") is not None:
        out["default_endpoint"] = data["defaultEndpoint"]
    if data.get("status") is not None:
        import capo_qbusiness.types.web_experience_status

        out["status"] = capo_qbusiness.types.web_experience_status._deserialize_json(
            data["status"]
        )
    return out
