"""Generated from Smithy shape ``com.amazonaws.appconfig#ValidatorTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.validator_type

ValidatorTypeList: TypeAlias = list["capo_appconfig.types.validator_type.ValidatorType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidatorTypeList:
    import capo_appconfig.types.validator_type

    out: ValidatorTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.validator_type._deserialize_json(item))
    return out
