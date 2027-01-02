"""Generated from Smithy shape ``com.amazonaws.iotwireless#FuotaTaskType``."""

from typing import Literal, TypeAlias, cast

"""<p>The FUOTA task type.</p>"""
FuotaTaskType: TypeAlias = Literal["LoRaWAN",]


# --- restJson1 ser/de ---
def _serialize_json(value: FuotaTaskType) -> str:
    return value


def _deserialize_json(data: str) -> FuotaTaskType:
    return cast(FuotaTaskType, data)
