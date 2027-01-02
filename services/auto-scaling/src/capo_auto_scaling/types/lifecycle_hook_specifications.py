"""Generated from Smithy shape ``com.amazonaws.autoscaling#LifecycleHookSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.lifecycle_hook_specification

LifecycleHookSpecifications: TypeAlias = list[
    "capo_auto_scaling.types.lifecycle_hook_specification.LifecycleHookSpecification"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LifecycleHookSpecifications, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.lifecycle_hook_specification

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.lifecycle_hook_specification._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: LifecycleHookSpecifications, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_auto_scaling.types.lifecycle_hook_specification

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_auto_scaling.types.lifecycle_hook_specification._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
