"""Generated from Smithy shape ``com.amazonaws.transcribe#VocabularySettingsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.vocabulary_settings_entry

VocabularySettingsList: TypeAlias = list[
    "capo_transcribe.types.vocabulary_settings_entry.VocabularySettingsEntry"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: VocabularySettingsList) -> list:
    import capo_transcribe.types.vocabulary_settings_entry

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.vocabulary_settings_entry._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: VocabularySettingsList) -> list:
    import capo_transcribe.types.vocabulary_settings_entry

    out: list = []
    for item in value:
        out.append(
            capo_transcribe.types.vocabulary_settings_entry._serialize_cbor(item)
        )
    return out
