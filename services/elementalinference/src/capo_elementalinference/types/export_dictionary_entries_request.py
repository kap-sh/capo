"""Generated from Smithy shape ``com.amazonaws.elementalinference#ExportDictionaryEntriesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.dictionary_id


class ExportDictionaryEntriesRequest(TypedDict, closed=True):
    id: "capo_elementalinference.types.dictionary_id.DictionaryId"
    """<p>The ID of the dictionary whose entries you want to export.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ExportDictionaryEntriesRequest) -> dict:
    out: dict = {}
    return out
