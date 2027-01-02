"""Generated from Smithy shape ``com.amazonaws.macie2#SensitiveData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.sensitive_data_item

SensitiveData: TypeAlias = list[
    "capo_macie2.types.sensitive_data_item.SensitiveDataItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SensitiveData:
    import capo_macie2.types.sensitive_data_item

    out: SensitiveData = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.sensitive_data_item._deserialize_json(item))
    return out
