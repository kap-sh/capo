"""Generated from Smithy shape ``com.amazonaws.autoscaling#PolicyNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.resource_name

PolicyNames: TypeAlias = list["capo_auto_scaling.types.resource_name.ResourceName"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: PolicyNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: PolicyNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
