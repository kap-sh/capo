"""Generated from Smithy shape ``com.amazonaws.dsql#VersionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of the most recent action for a major version of a cluster. The following statuses are available:</p> <dl> <dt>IN_PROGRESS</dt> <dd> <p>The action is in progress.</p> </dd> <dt>PENDING_MULTI_REGION_SYNC</dt> <dd> <p>In a multi-Region cluster, the action is waiting for the peer clusters.</p> </dd> <dt>COMPLETE</dt> <dd> <p>The action is complete.</p> </dd> <dt>FAILED</dt> <dd> <p>The action failed.</p> </dd> </dl>"""
VersionStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "PENDING_MULTI_REGION_SYNC",
    "COMPLETE",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: VersionStatus) -> str:
    return value


def deserialize_json(data: str) -> VersionStatus:
    return cast(VersionStatus, data)
