"""Generated from Smithy shape ``com.amazonaws.fsx#FileSystemMaintenanceOperation``."""

from typing import Literal, TypeAlias, cast

"""<p>An enumeration specifying the currently ongoing maintenance operation.</p>"""
FileSystemMaintenanceOperation: TypeAlias = Literal[
    "PATCHING",
    "BACKING_UP",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> FileSystemMaintenanceOperation:
    return cast(FileSystemMaintenanceOperation, data)
