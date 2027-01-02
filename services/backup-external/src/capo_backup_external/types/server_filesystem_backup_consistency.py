"""Generated from Smithy shape ``com.amazonaws.backupexternal#ServerFilesystemBackupConsistency``."""

from typing import Literal, TypeAlias, cast

"""Backup consistency behavior for a server filesystem backup. CRASH_CONSISTENT_* is only applicable to Windows servers."""
ServerFilesystemBackupConsistency: TypeAlias = Literal[
    "NON_CONSISTENT",
    "CRASH_CONSISTENT",
    "CRASH_CONSISTENT_FALLBACK_TO_NON_CONSISTENT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ServerFilesystemBackupConsistency) -> str:
    return value


def _deserialize_json(data: str) -> ServerFilesystemBackupConsistency:
    return cast(ServerFilesystemBackupConsistency, data)
