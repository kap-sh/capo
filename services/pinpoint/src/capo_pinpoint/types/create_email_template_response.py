"""Generated from Smithy shape ``com.amazonaws.pinpoint#CreateEmailTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.create_template_message_body


class CreateEmailTemplateResponse(TypedDict, closed=True):
    create_template_message_body: NotRequired[
        "capo_pinpoint.types.create_template_message_body.CreateTemplateMessageBody"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateEmailTemplateResponse:
    out: CreateEmailTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("CreateTemplateMessageBody") is not None:
        import capo_pinpoint.types.create_template_message_body

        out["create_template_message_body"] = (
            capo_pinpoint.types.create_template_message_body._deserialize_json(
                data["CreateTemplateMessageBody"]
            )
        )
    return out
