"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#VocabularyEntity``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.date_timestamp
    import capo_bedrock_data_automation.types.entity_description
    import capo_bedrock_data_automation.types.entity_id
    import capo_bedrock_data_automation.types.language
    import capo_bedrock_data_automation.types.phrase_list


class VocabularyEntity(TypedDict, closed=True):
    entity_id: NotRequired["capo_bedrock_data_automation.types.entity_id.EntityId"]
    description: NotRequired[
        "capo_bedrock_data_automation.types.entity_description.EntityDescription"
    ]
    language: NotRequired["capo_bedrock_data_automation.types.language.Language"]
    phrases: NotRequired["capo_bedrock_data_automation.types.phrase_list.PhraseList"]
    last_modified_time: NotRequired[
        "capo_bedrock_data_automation.types.date_timestamp.DateTimestamp"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VocabularyEntity:
    out: VocabularyEntity = {}  # type: ignore[typeddict-item]
    if data.get("entityId") is not None:
        out["entity_id"] = data["entityId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("language") is not None:
        import capo_bedrock_data_automation.types.language

        out["language"] = capo_bedrock_data_automation.types.language._deserialize_json(
            data["language"]
        )
    if data.get("phrases") is not None:
        import capo_bedrock_data_automation.types.phrase_list

        out["phrases"] = (
            capo_bedrock_data_automation.types.phrase_list._deserialize_json(
                data["phrases"]
            )
        )
    if data.get("lastModifiedTime") is not None:
        import capo_bedrock_data_automation.types.date_timestamp

        out["last_modified_time"] = (
            capo_bedrock_data_automation.types.date_timestamp._deserialize_json(
                data["lastModifiedTime"]
            )
        )
    return out


def _redact_sensitive(value: VocabularyEntity) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "phrases" in value:
        import capo_bedrock_data_automation.types.phrase_list

        out["phrases"] = (
            capo_bedrock_data_automation.types.phrase_list._redact_sensitive(
                value["phrases"]
            )
        )
    return out
