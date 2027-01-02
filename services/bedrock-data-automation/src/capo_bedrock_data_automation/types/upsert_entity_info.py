"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#UpsertEntityInfo``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_data_automation.errors import SerializationError
from capo_bedrock_data_automation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.vocabulary_entity_info


class UpsertEntityInfoVocabularyMember(TypedDict, closed=True):
    vocabulary: (
        "capo_bedrock_data_automation.types.vocabulary_entity_info.VocabularyEntityInfo"
    )


UpsertEntityInfo: TypeAlias = UpsertEntityInfoVocabularyMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: UpsertEntityInfo) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpsertEntityInfo: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "vocabulary" in value:
        import capo_bedrock_data_automation.types.vocabulary_entity_info

        return {
            "vocabulary": capo_bedrock_data_automation.types.vocabulary_entity_info._serialize_json(
                value["vocabulary"]
            )
        }
    else:
        raise SerializationError("UpsertEntityInfo: no variant present")


def _redact_sensitive(value: UpsertEntityInfo) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "vocabulary" in value:
        import capo_bedrock_data_automation.types.vocabulary_entity_info

        out["vocabulary"] = (
            capo_bedrock_data_automation.types.vocabulary_entity_info._redact_sensitive(
                value["vocabulary"]
            )
        )
    return out
