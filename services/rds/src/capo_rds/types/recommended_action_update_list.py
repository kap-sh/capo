"""Generated from Smithy shape ``com.amazonaws.rds#RecommendedActionUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rds.types.recommended_action_update

RecommendedActionUpdateList: TypeAlias = list[
    "capo_rds.types.recommended_action_update.RecommendedActionUpdate"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: RecommendedActionUpdateList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.recommended_action_update

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.recommended_action_update._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: RecommendedActionUpdateList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.recommended_action_update

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.recommended_action_update._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
