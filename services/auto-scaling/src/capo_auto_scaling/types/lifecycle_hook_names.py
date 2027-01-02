"""Generated from Smithy shape ``com.amazonaws.autoscaling#LifecycleHookNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.ascii_string_max_len255

LifecycleHookNames: TypeAlias = list[
    "capo_auto_scaling.types.ascii_string_max_len255.AsciiStringMaxLen255"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LifecycleHookNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: LifecycleHookNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
