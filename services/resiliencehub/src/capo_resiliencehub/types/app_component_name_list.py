"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AppComponentNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.string255

AppComponentNameList: TypeAlias = list["capo_resiliencehub.types.string255.String255"]


# --- restJson1 ser/de ---
def _serialize_json(value: AppComponentNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> AppComponentNameList:
    return [item for item in data if item is not None]
