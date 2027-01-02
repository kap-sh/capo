"""Generated from Smithy shape ``com.amazonaws.elasticache#LogDeliveryConfigurationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

LogDeliveryConfigurationStatus: TypeAlias = Literal[
    "active",
    "enabling",
    "modifying",
    "disabling",
    "error",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LogDeliveryConfigurationStatus:
    return cast(LogDeliveryConfigurationStatus, text)


def _deserialize_query(el: Element) -> LogDeliveryConfigurationStatus:
    return _from_query_text(el.text or "")
