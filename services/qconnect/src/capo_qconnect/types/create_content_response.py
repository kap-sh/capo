"""Generated from Smithy shape ``com.amazonaws.qconnect#CreateContentResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.content_data


class CreateContentResponse(TypedDict, closed=True):
    content: NotRequired["capo_qconnect.types.content_data.ContentData"]
    """<p>The content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateContentResponse:
    out: CreateContentResponse = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_qconnect.types.content_data

        out["content"] = capo_qconnect.types.content_data._deserialize_json(
            data["content"]
        )
    return out


def _redact_sensitive(value: CreateContentResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        import capo_qconnect.types.content_data

        out["content"] = capo_qconnect.types.content_data._redact_sensitive(
            value["content"]
        )
    return out
