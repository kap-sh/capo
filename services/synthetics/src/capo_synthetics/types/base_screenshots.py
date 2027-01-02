"""Generated from Smithy shape ``com.amazonaws.synthetics#BaseScreenshots``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.base_screenshot

BaseScreenshots: TypeAlias = list[
    "capo_synthetics.types.base_screenshot.BaseScreenshot"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BaseScreenshots) -> list:
    import capo_synthetics.types.base_screenshot

    out: list = []
    for item in value:
        out.append(capo_synthetics.types.base_screenshot._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BaseScreenshots:
    import capo_synthetics.types.base_screenshot

    out: BaseScreenshots = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.base_screenshot._deserialize_json(item))
    return out
