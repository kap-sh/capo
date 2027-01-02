"""Generated from Smithy shape ``com.amazonaws.continuum#IssuePatchDeliverySkippedReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.delivery_reason

IssuePatchDeliverySkippedReasons: TypeAlias = list[
    "capo_continuum.types.delivery_reason.DeliveryReason"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IssuePatchDeliverySkippedReasons:
    import capo_continuum.types.delivery_reason

    out: IssuePatchDeliverySkippedReasons = []
    for item in data:
        if item is None:
            continue
        out.append(capo_continuum.types.delivery_reason._deserialize_json(item))
    return out
