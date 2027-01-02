"""Generated from Smithy shape ``com.amazonaws.transcribe#LanguageIdSettingsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.language_code
    import capo_transcribe.types.language_id_settings

LanguageIdSettingsMap: TypeAlias = dict[
    "capo_transcribe.types.language_code.LanguageCode",
    "capo_transcribe.types.language_id_settings.LanguageIdSettings",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: LanguageIdSettingsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_transcribe.types.language_code
        import capo_transcribe.types.language_id_settings

        out[capo_transcribe.types.language_code._serialize_aws_json_1_1(key)] = (
            capo_transcribe.types.language_id_settings._serialize_aws_json_1_1(value)
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> LanguageIdSettingsMap:
    out: LanguageIdSettingsMap = {}
    for key, value in data.items():
        import capo_transcribe.types.language_code

        if value is None:
            continue
        import capo_transcribe.types.language_id_settings

        out[capo_transcribe.types.language_code._deserialize_aws_json_1_1(key)] = (
            capo_transcribe.types.language_id_settings._deserialize_aws_json_1_1(value)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(input_to_serialize: LanguageIdSettingsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_transcribe.types.language_code
        import capo_transcribe.types.language_id_settings

        out[capo_transcribe.types.language_code._serialize_cbor(key)] = (
            capo_transcribe.types.language_id_settings._serialize_cbor(value)
        )
    return out


def _deserialize_cbor(data: dict) -> LanguageIdSettingsMap:
    out: LanguageIdSettingsMap = {}
    for key, value in data.items():
        import capo_transcribe.types.language_code

        if value is None:
            continue
        import capo_transcribe.types.language_id_settings

        out[capo_transcribe.types.language_code._deserialize_cbor(key)] = (
            capo_transcribe.types.language_id_settings._deserialize_cbor(value)
        )
    return out
