"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ResourceSnapshotJobStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a resource snapshot job. <code>Running</code> means the job is actively running. <code>Stopped</code> means the job isn't running.</p>"""
ResourceSnapshotJobStatus: TypeAlias = Literal[
    "Running",
    "Stopped",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceSnapshotJobStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> ResourceSnapshotJobStatus:
    return cast(ResourceSnapshotJobStatus, data)
