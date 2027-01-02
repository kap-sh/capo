"""Generated from Smithy shape ``com.amazonaws.translate#TranslatedDocument``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_translate.types.translated_document_content


class TranslatedDocument(TypedDict, closed=True):
    content: (
        "capo_translate.types.translated_document_content.TranslatedDocumentContent"
    )
    """<p>The document containing the translated content.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TranslatedDocument:
    out: TranslatedDocument = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        import capo_translate.types.translated_document_content

        out["content"] = (
            capo_translate.types.translated_document_content._deserialize_aws_json_1_1(
                data["Content"]
            )
        )
    else:
        out["content"] = b""
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> TranslatedDocument:
    out: TranslatedDocument = {}  # type: ignore[typeddict-item]
    if data.get("Content") is not None:
        import capo_translate.types.translated_document_content

        out["content"] = (
            capo_translate.types.translated_document_content._deserialize_cbor(
                data["Content"]
            )
        )
    else:
        out["content"] = b""
    return out


def _redact_sensitive(value: TranslatedDocument) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    return out
