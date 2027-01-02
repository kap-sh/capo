"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityReplacementValueListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam.types.string_type

workloadIdentityReplacementValueListType: TypeAlias = list[
    "capo_iam.types.string_type.stringType"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: workloadIdentityReplacementValueListType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: workloadIdentityReplacementValueListType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
