"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfSegmentDeliveryConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.segment_delivery_configuration

__listOfSegmentDeliveryConfiguration: TypeAlias = list[
    "capo_mediatailor.types.segment_delivery_configuration.SegmentDeliveryConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfSegmentDeliveryConfiguration) -> list:
    import capo_mediatailor.types.segment_delivery_configuration

    out: list = []
    for item in value:
        out.append(
            capo_mediatailor.types.segment_delivery_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> __listOfSegmentDeliveryConfiguration:
    import capo_mediatailor.types.segment_delivery_configuration

    out: __listOfSegmentDeliveryConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mediatailor.types.segment_delivery_configuration._deserialize_json(
                item
            )
        )
    return out
