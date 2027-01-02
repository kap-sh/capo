"""Generated from Smithy shape ``com.amazonaws.appflow#GoogleAnalyticsConnectorOperator``."""

from typing import Literal, TypeAlias, cast

GoogleAnalyticsConnectorOperator: TypeAlias = Literal[
    "PROJECTION",
    "BETWEEN",
]


# --- restJson1 ser/de ---
def _serialize_json(value: GoogleAnalyticsConnectorOperator) -> str:
    return value


def _deserialize_json(data: str) -> GoogleAnalyticsConnectorOperator:
    return cast(GoogleAnalyticsConnectorOperator, data)
