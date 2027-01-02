"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateTemplateActiveVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.message_body


class UpdateTemplateActiveVersionResponse(TypedDict, closed=True):
    message_body: NotRequired["capo_pinpoint.types.message_body.MessageBody"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTemplateActiveVersionResponse:
    out: UpdateTemplateActiveVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageBody") is not None:
        import capo_pinpoint.types.message_body

        out["message_body"] = capo_pinpoint.types.message_body._deserialize_json(
            data["MessageBody"]
        )
    return out
