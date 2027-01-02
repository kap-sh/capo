"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#RdsDbSnapshotAccountIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.rds_db_snapshot_account_id

RdsDbSnapshotAccountIdsList: TypeAlias = list[
    "capo_accessanalyzer.types.rds_db_snapshot_account_id.RdsDbSnapshotAccountId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RdsDbSnapshotAccountIdsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RdsDbSnapshotAccountIdsList:
    return [item for item in data if item is not None]
