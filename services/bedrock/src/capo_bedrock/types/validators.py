"""Generated from Smithy shape ``com.amazonaws.bedrock#Validators``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.validator

Validators: TypeAlias = list["capo_bedrock.types.validator.Validator"]


# --- restJson1 ser/de ---
def _serialize_json(value: Validators) -> list:
    import capo_bedrock.types.validator

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.validator._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Validators:
    import capo_bedrock.types.validator

    out: Validators = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.validator._deserialize_json(item))
    return out
