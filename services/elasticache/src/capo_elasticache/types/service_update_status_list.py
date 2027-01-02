"""Generated from Smithy shape ``com.amazonaws.elasticache#ServiceUpdateStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.service_update_status

ServiceUpdateStatusList: TypeAlias = list[
    "capo_elasticache.types.service_update_status.ServiceUpdateStatus"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ServiceUpdateStatusList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.service_update_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.service_update_status._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ServiceUpdateStatusList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.service_update_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.service_update_status._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
