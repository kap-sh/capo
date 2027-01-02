"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#RdsDbClusterSnapshotAccountIdsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.rds_db_cluster_snapshot_account_id

RdsDbClusterSnapshotAccountIdsList: TypeAlias = list[
    "capo_accessanalyzer.types.rds_db_cluster_snapshot_account_id.RdsDbClusterSnapshotAccountId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RdsDbClusterSnapshotAccountIdsList) -> list:
    return list(value)


def _deserialize_json(data: list) -> RdsDbClusterSnapshotAccountIdsList:
    return [item for item in data if item is not None]
