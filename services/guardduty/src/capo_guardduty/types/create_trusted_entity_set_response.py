"""Generated from Smithy shape ``com.amazonaws.guardduty#CreateTrustedEntitySetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class CreateTrustedEntitySetResponse(TypedDict, closed=True):
    trusted_entity_set_id: NotRequired["capo_guardduty.types.string.String"]
    """<p>The ID returned by GuardDuty after creation of the trusted entity set resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTrustedEntitySetResponse:
    out: CreateTrustedEntitySetResponse = {}  # type: ignore[typeddict-item]
    if data.get("trustedEntitySetId") is not None:
        out["trusted_entity_set_id"] = data["trustedEntitySetId"]
    return out
