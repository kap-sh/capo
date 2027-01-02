"""Generated from Smithy shape ``com.amazonaws.autoscaling#Tags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.tag

Tags: TypeAlias = list["capo_auto_scaling.types.tag.Tag"]


# --- awsQuery ser/de ---
def _serialize_query(value: Tags, pairs: list[tuple[str, str]], prefix: str) -> None:
    import capo_auto_scaling.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.tag._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: Tags, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.tag._serialize_query(item, pairs, f"{prefix}.{n}")
