"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#VocabularyEntityInfo``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.entity_description
    import capo_bedrock_data_automation.types.entity_id
    import capo_bedrock_data_automation.types.language
    import capo_bedrock_data_automation.types.phrase_list


class VocabularyEntityInfo(TypedDict, closed=True):
    entity_id: NotRequired["capo_bedrock_data_automation.types.entity_id.EntityId"]
    description: NotRequired[
        "capo_bedrock_data_automation.types.entity_description.EntityDescription"
    ]
    language: "capo_bedrock_data_automation.types.language.Language"
    phrases: "capo_bedrock_data_automation.types.phrase_list.PhraseList"


# --- restJson1 ser/de ---
def _serialize_json(value: VocabularyEntityInfo) -> dict:
    out: dict = {}
    if "entity_id" in value:
        out["entityId"] = value["entity_id"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_bedrock_data_automation.types.language

    out["language"] = capo_bedrock_data_automation.types.language._serialize_json(
        value["language"]
    )
    import capo_bedrock_data_automation.types.phrase_list

    out["phrases"] = capo_bedrock_data_automation.types.phrase_list._serialize_json(
        value["phrases"]
    )
    return out


def _redact_sensitive(value: VocabularyEntityInfo) -> dict[str, Any]:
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
