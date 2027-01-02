"""Generated from Smithy shape ``com.amazonaws.qbusiness#WebExperiences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.web_experience

WebExperiences: TypeAlias = list["capo_qbusiness.types.web_experience.WebExperience"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> WebExperiences:
    import capo_qbusiness.types.web_experience

    out: WebExperiences = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.web_experience._deserialize_json(item))
    return out
