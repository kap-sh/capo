"""Generated from Smithy shape ``com.amazonaws.agentregistry#RegistryRecordFilterName``."""

from typing import Literal, TypeAlias

"""<p> The attribute to filter registry records on.</p>"""
RegistryRecordFilterName: TypeAlias = Literal[
    "recordType",
    "descriptorType",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegistryRecordFilterName) -> str:
    return value
