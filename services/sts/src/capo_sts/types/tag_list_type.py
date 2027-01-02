"""Generated from Smithy shape ``com.amazonaws.sts#tagListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sts.types.tag

tagListType: TypeAlias = list["capo_sts.types.tag.Tag"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: tagListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.tag._serialize_query(item, pairs, f"{prefix}.member.{n}")


def _serialize_query_flat(
    value: tagListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_sts.types.tag

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_sts.types.tag._serialize_query(item, pairs, f"{prefix}.{n}")
