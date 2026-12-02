"""Generated from Smithy shape ``com.amazonaws.continuum#IssuePatchDeliverySkippedReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.delivery_reason

IssuePatchDeliverySkippedReasons: TypeAlias = list[
    "capo_continuum.types.delivery_reason.DeliveryReason"
]


# --- restJson1 ser/de ---
def serialize_json(value: IssuePatchDeliverySkippedReasons) -> list:
    import capo_continuum.types.delivery_reason

    out: list = []
    for item in value:
        out.append(capo_continuum.types.delivery_reason.serialize_json(item))
    return out


def deserialize_json(data: list) -> IssuePatchDeliverySkippedReasons:
    import capo_continuum.types.delivery_reason

    out: IssuePatchDeliverySkippedReasons = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.delivery_reason.deserialize_json(item))
    return out
