"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#Message``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.custom_payload
    import capo_lex_models_v2.types.image_response_card
    import capo_lex_models_v2.types.plain_text_message
    import capo_lex_models_v2.types.ssml_message


class Message(TypedDict, closed=True):
    plain_text_message: NotRequired[
        "capo_lex_models_v2.types.plain_text_message.PlainTextMessage"
    ]
    """<p>A message in plain text format.</p>"""
    custom_payload: NotRequired["capo_lex_models_v2.types.custom_payload.CustomPayload"]
    """<p>A message in a custom format defined by the client application.</p>"""
    ssml_message: NotRequired["capo_lex_models_v2.types.ssml_message.SSMLMessage"]
    """<p>A message in Speech Synthesis Markup Language (SSML).</p>"""
    image_response_card: NotRequired[
        "capo_lex_models_v2.types.image_response_card.ImageResponseCard"
    ]
    """<p>A message that defines a response card that the client application can show to the user.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Message) -> dict:
    out: dict = {}
    if "plain_text_message" in value:
        import capo_lex_models_v2.types.plain_text_message

        out["plainTextMessage"] = (
            capo_lex_models_v2.types.plain_text_message._serialize_json(
                value["plain_text_message"]
            )
        )
    if "custom_payload" in value:
        import capo_lex_models_v2.types.custom_payload

        out["customPayload"] = capo_lex_models_v2.types.custom_payload._serialize_json(
            value["custom_payload"]
        )
    if "ssml_message" in value:
        import capo_lex_models_v2.types.ssml_message

        out["ssmlMessage"] = capo_lex_models_v2.types.ssml_message._serialize_json(
            value["ssml_message"]
        )
    if "image_response_card" in value:
        import capo_lex_models_v2.types.image_response_card

        out["imageResponseCard"] = (
            capo_lex_models_v2.types.image_response_card._serialize_json(
                value["image_response_card"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Message:
    out: Message = {}  # type: ignore[typeddict-item]
    if data.get("plainTextMessage") is not None:
        import capo_lex_models_v2.types.plain_text_message

        out["plain_text_message"] = (
            capo_lex_models_v2.types.plain_text_message._deserialize_json(
                data["plainTextMessage"]
            )
        )
    if data.get("customPayload") is not None:
        import capo_lex_models_v2.types.custom_payload

        out["custom_payload"] = (
            capo_lex_models_v2.types.custom_payload._deserialize_json(
                data["customPayload"]
            )
        )
    if data.get("ssmlMessage") is not None:
        import capo_lex_models_v2.types.ssml_message

        out["ssml_message"] = capo_lex_models_v2.types.ssml_message._deserialize_json(
            data["ssmlMessage"]
        )
    if data.get("imageResponseCard") is not None:
        import capo_lex_models_v2.types.image_response_card

        out["image_response_card"] = (
            capo_lex_models_v2.types.image_response_card._deserialize_json(
                data["imageResponseCard"]
            )
        )
    return out
