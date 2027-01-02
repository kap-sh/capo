"""Generated from Smithy shape ``com.amazonaws.mq#PromoteMode``."""

from typing import Literal, TypeAlias

"""<p>The Promote mode requested.</p>"""
PromoteMode: TypeAlias = Literal[
    "SWITCHOVER",
    "FAILOVER",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PromoteMode) -> str:
    return value
