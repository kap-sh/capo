"""Generated from Smithy shape ``com.amazonaws.elasticache#UpdateActionStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elasticache.types.update_action_status

UpdateActionStatusList: TypeAlias = list[
    "capo_elasticache.types.update_action_status.UpdateActionStatus"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateActionStatusList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.update_action_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.update_action_status._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: UpdateActionStatusList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elasticache.types.update_action_status

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elasticache.types.update_action_status._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
