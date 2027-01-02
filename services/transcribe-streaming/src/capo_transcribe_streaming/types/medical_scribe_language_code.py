"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#MedicalScribeLanguageCode``."""

from typing import Literal, TypeAlias, cast

MedicalScribeLanguageCode: TypeAlias = Literal["en-US",]


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeLanguageCode) -> str:
    return value


def _deserialize_json(data: str) -> MedicalScribeLanguageCode:
    return cast(MedicalScribeLanguageCode, data)
