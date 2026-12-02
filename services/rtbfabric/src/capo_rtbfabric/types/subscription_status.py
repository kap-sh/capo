"""Generated from Smithy shape ``com.amazonaws.rtbfabric#SubscriptionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether your access to the module is current.</p>"""
SubscriptionStatus: TypeAlias = Literal[
    "ACTIVE",
    "EXPIRED",
]


# --- restJson1 ser/de ---
def serialize_json(value: SubscriptionStatus) -> str:
    return value


def deserialize_json(data: str) -> SubscriptionStatus:
    return cast(SubscriptionStatus, data)
