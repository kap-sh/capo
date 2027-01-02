"""Generated from Smithy shape ``com.amazonaws.rtbfabric#SubscriptionType``."""

from typing import Literal, TypeAlias, cast

"""<p>Indicates the type of access that you have to a module, such as a subscription, a private share, or a built-in.</p>"""
SubscriptionType: TypeAlias = Literal[
    "MARKETPLACE",
    "PRIVATE",
    "AWS_BUILT_IN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubscriptionType) -> str:
    return value


def _deserialize_json(data: str) -> SubscriptionType:
    return cast(SubscriptionType, data)
