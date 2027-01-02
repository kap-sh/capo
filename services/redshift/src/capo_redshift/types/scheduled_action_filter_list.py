"""Generated from Smithy shape ``com.amazonaws.redshift#ScheduledActionFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.scheduled_action_filter

ScheduledActionFilterList: TypeAlias = list[
    "capo_redshift.types.scheduled_action_filter.ScheduledActionFilter"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ScheduledActionFilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.scheduled_action_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.scheduled_action_filter._serialize_query(
            item, pairs, f"{prefix}.ScheduledActionFilter.{n}"
        )


def _serialize_query_flat(
    value: ScheduledActionFilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.scheduled_action_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.scheduled_action_filter._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
