"""Generated from Smithy shape ``com.amazonaws.iam#serviceNamespaceListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam.types.service_namespace_type

serviceNamespaceListType: TypeAlias = list[
    "capo_iam.types.service_namespace_type.serviceNamespaceType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: serviceNamespaceListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: serviceNamespaceListType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
