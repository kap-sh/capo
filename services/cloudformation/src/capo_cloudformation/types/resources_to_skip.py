"""Generated from Smithy shape ``com.amazonaws.cloudformation#ResourcesToSkip``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudformation.types.resource_to_skip

ResourcesToSkip: TypeAlias = list[
    "capo_cloudformation.types.resource_to_skip.ResourceToSkip"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ResourcesToSkip, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ResourcesToSkip, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
