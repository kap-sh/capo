"""Generated from Smithy shape ``com.amazonaws.ses#ConfigurationSetAttribute``."""

from typing import Literal, TypeAlias

ConfigurationSetAttribute: TypeAlias = Literal[
    "eventDestinations",
    "trackingOptions",
    "deliveryOptions",
    "reputationOptions",
]


# --- awsQuery ser/de ---
def to_query_text(value: ConfigurationSetAttribute) -> str:
    return value


def serialize_query(
    value: ConfigurationSetAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))
