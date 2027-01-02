"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#ResponseCard``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_runtime_service.types.content_type
    import capo_lex_runtime_service.types.generic_attachment_list
    import capo_lex_runtime_service.types.string


class ResponseCard(TypedDict, closed=True):
    version: NotRequired["capo_lex_runtime_service.types.string.String"]
    """<p>The version of the response card format.</p>"""
    content_type: NotRequired["capo_lex_runtime_service.types.content_type.ContentType"]
    """<p>The content type of the response.</p>"""
    generic_attachments: NotRequired[
        "capo_lex_runtime_service.types.generic_attachment_list.genericAttachmentList"
    ]
    """<p>An array of attachment objects representing options.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResponseCard:
    out: ResponseCard = {}  # type: ignore[typeddict-item]
    if data.get("version") is not None:
        out["version"] = data["version"]
    if data.get("contentType") is not None:
        import capo_lex_runtime_service.types.content_type

        out["content_type"] = (
            capo_lex_runtime_service.types.content_type._deserialize_json(
                data["contentType"]
            )
        )
    if data.get("genericAttachments") is not None:
        import capo_lex_runtime_service.types.generic_attachment_list

        out["generic_attachments"] = (
            capo_lex_runtime_service.types.generic_attachment_list._deserialize_json(
                data["genericAttachments"]
            )
        )
    return out
