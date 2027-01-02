"""Generated from Smithy shape ``com.amazonaws.backupexternal#VmwareVmBackupConsistency``."""

from typing import Literal, TypeAlias, cast

VmwareVmBackupConsistency: TypeAlias = Literal[
    "APP_CONSISTENT_FALLBACK_TO_CRASH_CONSISTENT",
    "APP_CONSISTENT",
    "CRASH_CONSISTENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: VmwareVmBackupConsistency) -> str:
    return value


def _deserialize_json(data: str) -> VmwareVmBackupConsistency:
    return cast(VmwareVmBackupConsistency, data)
