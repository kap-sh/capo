"""Generated from Smithy shape ``com.amazonaws.quicksight#ScheduleState``."""

from typing import Literal, TypeAlias, cast

"""<p>The state of a knowledge base refresh schedule. Valid values include:</p> <ul> <li> <p> <code>ENABLED</code> – The schedule is active and runs refreshes at the configured frequency.</p> </li> <li> <p> <code>DISABLED</code> – The schedule is inactive and doesn't run refreshes.</p> </li> </ul>"""
ScheduleState: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ScheduleState) -> str:
    return value


def _deserialize_json(data: str) -> ScheduleState:
    return cast(ScheduleState, data)
