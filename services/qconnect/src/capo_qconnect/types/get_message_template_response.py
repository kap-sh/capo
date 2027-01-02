"""Generated from Smithy shape ``com.amazonaws.qconnect#GetMessageTemplateResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.extended_message_template_data


class GetMessageTemplateResponse(TypedDict, closed=True):
    message_template: NotRequired[
        "capo_qconnect.types.extended_message_template_data.ExtendedMessageTemplateData"
    ]
    """<p>The message template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMessageTemplateResponse:
    out: GetMessageTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("messageTemplate") is not None:
        import capo_qconnect.types.extended_message_template_data

        out["message_template"] = (
            capo_qconnect.types.extended_message_template_data._deserialize_json(
                data["messageTemplate"]
            )
        )
    return out


def _redact_sensitive(value: GetMessageTemplateResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "message_template" in value:
        import capo_qconnect.types.extended_message_template_data

        out["message_template"] = (
            capo_qconnect.types.extended_message_template_data._redact_sensitive(
                value["message_template"]
            )
        )
    return out
