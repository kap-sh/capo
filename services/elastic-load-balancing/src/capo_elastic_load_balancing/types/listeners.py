"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#Listeners``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.listener

Listeners: TypeAlias = list["capo_elastic_load_balancing.types.listener.Listener"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: Listeners, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.listener

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.listener._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: Listeners, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.listener

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.listener._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
