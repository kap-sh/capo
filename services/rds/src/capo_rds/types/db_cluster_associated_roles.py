"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterAssociatedRoles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_associated_role

DBClusterAssociatedRoles: TypeAlias = list[
    "capo_rds.types.db_cluster_associated_role.DBClusterAssociatedRole"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DBClusterAssociatedRoles, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_associated_role

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_associated_role._serialize_query(
            item, pairs, f"{prefix}.DBClusterAssociatedRole.{n}"
        )


def _serialize_query_flat(
    value: DBClusterAssociatedRoles, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_associated_role

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_associated_role._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
