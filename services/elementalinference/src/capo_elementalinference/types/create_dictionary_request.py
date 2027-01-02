"""Generated from Smithy shape ``com.amazonaws.elementalinference#CreateDictionaryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elementalinference.types.dictionary_entries_payload
    import capo_elementalinference.types.dictionary_language
    import capo_elementalinference.types.resource_name
    import capo_elementalinference.types.tag_map


class CreateDictionaryRequest(TypedDict, closed=True):
    name: "capo_elementalinference.types.resource_name.ResourceName"
    """<p>A user-friendly name for this dictionary.</p>"""
    language: "capo_elementalinference.types.dictionary_language.DictionaryLanguage"
    """<p>The language of the dictionary entries. Specify the language using an ISO 639-2/T three-letter code. Supported values: </p> <ul> <li> <p>eng – English</p> </li> <li> <p>fra – French</p> </li> <li> <p>ita – Italian</p> </li> <li> <p>deu – German</p> </li> <li> <p>spa – Spanish</p> </li> <li> <p>por – Portuguese</p> </li> <li> <p>ara – Arabic</p> </li> </ul>"""
    entries: NotRequired[
        "capo_elementalinference.types.dictionary_entries_payload.DictionaryEntriesPayload"
    ]
    """<p>The dictionary entries payload. Contains the custom words and phrases for the dictionary. Maximum size is 40,960 characters. </p>"""
    tags: NotRequired["capo_elementalinference.types.tag_map.TagMap"]
    """<p>Optional tags to associate with the dictionary.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDictionaryRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_elementalinference.types.dictionary_language

    out["language"] = capo_elementalinference.types.dictionary_language._serialize_json(
        value["language"]
    )
    if "entries" in value:
        out["entries"] = value["entries"]
    if "tags" in value:
        import capo_elementalinference.types.tag_map

        out["tags"] = capo_elementalinference.types.tag_map._serialize_json(
            value["tags"]
        )
    return out
