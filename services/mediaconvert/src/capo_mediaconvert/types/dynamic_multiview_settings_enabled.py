"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DynamicMultiviewSettingsEnabled``."""

from typing import Literal, TypeAlias, cast

"""Choose Enabled to encode this video output for Dynamic Multiview. With no regions, the whole frame is one view in the presentation. With regions, only those rectangles can be replaced. Keep the default value, Disabled, to leave Dynamic Multiview off; regions must then be empty and Border width blank. Dynamic Multiview outputs must be progressive and use a Dynamic sub-GOP of Static. MediaConvert also overrides some encoder settings on these outputs: Explicit weighted prediction for H.264, and Tree block size and MV temporal predictor for H.265."""
DynamicMultiviewSettingsEnabled: TypeAlias = Literal[
    "DISABLED",
    "ENABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DynamicMultiviewSettingsEnabled) -> str:
    return value


def _deserialize_json(data: str) -> DynamicMultiviewSettingsEnabled:
    return cast(DynamicMultiviewSettingsEnabled, data)
