"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#DeliveryMethod``."""

from typing import Literal, TypeAlias, cast

"""How a dataset is delivered."""
DeliveryMethod: TypeAlias = Literal["S3",]


# --- restJson1 ser/de ---
def _serialize_json(value: DeliveryMethod) -> str:
    return value


def _deserialize_json(data: str) -> DeliveryMethod:
    return cast(DeliveryMethod, data)
