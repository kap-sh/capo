"""Generated from Smithy shape ``com.amazonaws.wisdom#DeleteAssistantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.uuid_or_arn


class DeleteAssistantRequest(TypedDict, closed=True):
    assistant_id: "capo_wisdom.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the Wisdom assistant. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAssistantRequest) -> dict:
    out: dict = {}
    return out
