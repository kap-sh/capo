"""Generated from Smithy shape ``com.amazonaws.apiportal#DesiredPublishStatus``."""

from typing import Literal, TypeAlias, cast

"""The terminal publish state a caller can request for a portal via UpdatePortalPublishStatus. Only the two client-requestable targets are modeled here; the transient and failed states in PublishStatus are set by the service and are not valid caller input."""
DesiredPublishStatus: TypeAlias = Literal[
    "PUBLISHED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: DesiredPublishStatus) -> str:
    return value


def deserialize_json(data: str) -> DesiredPublishStatus:
    return cast(DesiredPublishStatus, data)
