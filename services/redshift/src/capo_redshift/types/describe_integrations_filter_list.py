"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeIntegrationsFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.describe_integrations_filter

DescribeIntegrationsFilterList: TypeAlias = list[
    "capo_redshift.types.describe_integrations_filter.DescribeIntegrationsFilter"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeIntegrationsFilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.describe_integrations_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.describe_integrations_filter._serialize_query(
            item, pairs, f"{prefix}.DescribeIntegrationsFilter.{n}"
        )


def _serialize_query_flat(
    value: DescribeIntegrationsFilterList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.describe_integrations_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.describe_integrations_filter._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
