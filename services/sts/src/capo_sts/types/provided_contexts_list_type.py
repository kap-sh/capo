"""Generated from Smithy shape ``com.amazonaws.sts#ProvidedContextsListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sts.types.provided_context

ProvidedContextsListType: TypeAlias = list[
    "capo_sts.types.provided_context.ProvidedContext"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ProvidedContextsListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.provided_context

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.provided_context._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: ProvidedContextsListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.provided_context

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.provided_context._serialize_query(item, pairs, f"{prefix}.{n}")
