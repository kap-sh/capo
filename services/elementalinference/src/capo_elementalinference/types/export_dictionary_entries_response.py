"""Generated from Smithy shape ``com.amazonaws.elementalinference#ExportDictionaryEntriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.dictionary_entries_payload


class ExportDictionaryEntriesResponse(TypedDict, closed=True):
    entries: NotRequired[
        "capo_elementalinference.types.dictionary_entries_payload.DictionaryEntriesPayload"
    ]
    """<p>The dictionary entries payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportDictionaryEntriesResponse:
    out: ExportDictionaryEntriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("entries") is not None:
        out["entries"] = data["entries"]
    return out
