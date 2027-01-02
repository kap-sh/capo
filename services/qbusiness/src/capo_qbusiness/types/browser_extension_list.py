"""Generated from Smithy shape ``com.amazonaws.qbusiness#BrowserExtensionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.browser_extension

BrowserExtensionList: TypeAlias = list[
    "capo_qbusiness.types.browser_extension.BrowserExtension"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BrowserExtensionList) -> list:
    return list(value)


def _deserialize_json(data: list) -> BrowserExtensionList:
    return [item for item in data if item is not None]
