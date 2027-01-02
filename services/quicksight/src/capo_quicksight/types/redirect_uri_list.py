"""Generated from Smithy shape ``com.amazonaws.quicksight#RedirectUriList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.uri

RedirectUriList: TypeAlias = list["capo_quicksight.types.uri.Uri"]


# --- restJson1 ser/de ---
def _serialize_json(value: RedirectUriList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RedirectUriList:
    return [item for item in data if item is not None]
