"""Generated from Smithy shape ``com.amazonaws.devopsagent#NotificationFilterTriageOutcome``."""

from typing import Literal, TypeAlias, cast

NotificationFilterTriageOutcome: TypeAlias = Literal[
    "LINKED",
    "SKIPPED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationFilterTriageOutcome) -> str:
    return value


def _deserialize_json(data: str) -> NotificationFilterTriageOutcome:
    return cast(NotificationFilterTriageOutcome, data)
