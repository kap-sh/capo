"""Generated from Smithy shape ``com.amazonaws.ses#ConfigurationSetAttribute``."""

from typing import Literal, TypeAlias

ConfigurationSetAttribute: TypeAlias = Literal[
    "eventDestinations",
    "trackingOptions",
    "deliveryOptions",
    "reputationOptions",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ConfigurationSetAttribute) -> str:
    return value


def _serialize_query(
    value: ConfigurationSetAttribute, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))
