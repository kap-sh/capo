"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#DeliveryState``."""

from typing import Literal, TypeAlias, cast

"""The delivery state of a data subscription, from your point of view as the subscriber: - ACTIVE: data is being delivered normally and your bucket is current. - INITIAL_DELIVERY: the first fill of the dataset's history is in progress. See initialDeliveryProgress for how many days have been delivered. - DELAYED: delivery is more than 48 hours behind. No action is needed from you; delivery catches up on its own. - ACTION_NEEDED: the last write to your bucket was refused. Fix the bucket policy or the KMS key policy, then delivery resumes. See deliveryStateMessage for details. - CANCELLED: the subscription was deleted and no further data is delivered. Data already delivered stays in your bucket."""
DeliveryState: TypeAlias = Literal[
    "ACTIVE",
    "INITIAL_DELIVERY",
    "DELAYED",
    "ACTION_NEEDED",
    "CANCELLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DeliveryState) -> str:
    return value


def deserialize_json(data: str) -> DeliveryState:
    return cast(DeliveryState, data)
