"""Generated from Smithy shape ``com.amazonaws.rds#DBSnapshotTenantDatabasesList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_snapshot_tenant_database

DBSnapshotTenantDatabasesList: TypeAlias = list[
    "capo_rds.types.db_snapshot_tenant_database.DBSnapshotTenantDatabase"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBSnapshotTenantDatabasesList:
    import capo_rds.types.db_snapshot_tenant_database

    out: DBSnapshotTenantDatabasesList = []
    for child in el.findall("DBSnapshotTenantDatabase"):
        out.append(capo_rds.types.db_snapshot_tenant_database._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBSnapshotTenantDatabasesList:
    import capo_rds.types.db_snapshot_tenant_database

    out: DBSnapshotTenantDatabasesList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_snapshot_tenant_database._deserialize_query(child))
    return out
