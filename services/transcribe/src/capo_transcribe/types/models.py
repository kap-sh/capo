"""Generated from Smithy shape ``com.amazonaws.transcribe#Models``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transcribe.types.language_model

Models: TypeAlias = list["capo_transcribe.types.language_model.LanguageModel"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Models:
    import capo_transcribe.types.language_model

    out: Models = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.language_model._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Models:
    import capo_transcribe.types.language_model

    out: Models = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transcribe.types.language_model._deserialize_cbor(item))
    return out
