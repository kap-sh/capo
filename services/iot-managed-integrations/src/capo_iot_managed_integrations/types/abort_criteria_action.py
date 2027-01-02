"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#AbortCriteriaAction``."""

from typing import Literal, TypeAlias, cast

AbortCriteriaAction: TypeAlias = Literal["CANCEL",]


# --- restJson1 ser/de ---
def _serialize_json(value: AbortCriteriaAction) -> str:
    return value


def _deserialize_json(data: str) -> AbortCriteriaAction:
    return cast(AbortCriteriaAction, data)
