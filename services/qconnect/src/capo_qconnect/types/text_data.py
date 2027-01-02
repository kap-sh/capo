"""Generated from Smithy shape ``com.amazonaws.qconnect#TextData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.document_text


class TextData(TypedDict, closed=True):
    title: NotRequired["capo_qconnect.types.document_text.DocumentText"]
    excerpt: NotRequired["capo_qconnect.types.document_text.DocumentText"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TextData:
    out: TextData = {}  # type: ignore[typeddict-item]
    if data.get("title") is not None:
        import capo_qconnect.types.document_text

        out["title"] = capo_qconnect.types.document_text._deserialize_json(
            data["title"]
        )
    if data.get("excerpt") is not None:
        import capo_qconnect.types.document_text

        out["excerpt"] = capo_qconnect.types.document_text._deserialize_json(
            data["excerpt"]
        )
    return out


def _redact_sensitive(value: TextData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        import capo_qconnect.types.document_text

        out["title"] = capo_qconnect.types.document_text._redact_sensitive(
            value["title"]
        )
    if "excerpt" in value:
        import capo_qconnect.types.document_text

        out["excerpt"] = capo_qconnect.types.document_text._redact_sensitive(
            value["excerpt"]
        )
    return out
