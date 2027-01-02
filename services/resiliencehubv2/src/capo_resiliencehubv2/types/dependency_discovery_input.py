"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#DependencyDiscoveryInput``."""

from typing import Literal, TypeAlias

"""<p>Caller-settable values for dependency discovery. INITIALIZING is system-managed.</p>"""
DependencyDiscoveryInput: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DependencyDiscoveryInput) -> str:
    return value
