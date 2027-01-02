"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeIntegrationsFilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.string

DescribeIntegrationsFilterValueList: TypeAlias = list[
    "capo_redshift.types.string.String"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeIntegrationsFilterValueList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.Value.{n}", str(item)))


def _serialize_query_flat(
    value: DescribeIntegrationsFilterValueList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
