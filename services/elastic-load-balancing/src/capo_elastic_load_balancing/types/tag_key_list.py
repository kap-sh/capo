"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.tag_key_only

TagKeyList: TypeAlias = list[
    "capo_elastic_load_balancing.types.tag_key_only.TagKeyOnly"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: TagKeyList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.tag_key_only

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.tag_key_only._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: TagKeyList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing.types.tag_key_only

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing.types.tag_key_only._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
