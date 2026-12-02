"""Generated from Smithy shape ``com.amazonaws.appmonetization#ServiceEventStatus``."""

from typing import Literal, TypeAlias, cast

"""Acceptance status of an asynchronously-recorded AWS service event."""
ServiceEventStatus: TypeAlias = Literal["ACCEPTED",]


# --- restJson1 ser/de ---
def serialize_json(value: ServiceEventStatus) -> str:
    return value


def deserialize_json(data: str) -> ServiceEventStatus:
    return cast(ServiceEventStatus, data)
