"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#ExpirationCriterion``."""

from typing import Literal, TypeAlias, cast

ExpirationCriterion: TypeAlias = Literal["CREATED_TIMESTAMP",]


# --- restJson1 ser/de ---
def _serialize_json(value: ExpirationCriterion) -> str:
    return value


def _deserialize_json(data: str) -> ExpirationCriterion:
    return cast(ExpirationCriterion, data)
