"""Generated from Smithy shape ``com.amazonaws.mediaconvert#CmfcTimedMetadataBoxVersion``."""

from typing import Literal, TypeAlias, cast

"""Specify the event message box (eMSG) version for ID3 timed metadata in your output. For more information, see ISO/IEC 23009-1:2022 section 5.10.3.3.3 Syntax. Leave blank to use the default value Version 0. When you specify Version 1, you must also set ID3 metadata to Passthrough."""
CmfcTimedMetadataBoxVersion: TypeAlias = Literal[
    "VERSION_0",
    "VERSION_1",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CmfcTimedMetadataBoxVersion) -> str:
    return value


def _deserialize_json(data: str) -> CmfcTimedMetadataBoxVersion:
    return cast(CmfcTimedMetadataBoxVersion, data)
