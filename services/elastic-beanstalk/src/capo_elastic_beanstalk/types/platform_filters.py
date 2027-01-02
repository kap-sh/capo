"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#PlatformFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_filter

PlatformFilters: TypeAlias = list[
    "capo_elastic_beanstalk.types.platform_filter.PlatformFilter"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: PlatformFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.platform_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.platform_filter._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _serialize_query_flat(
    value: PlatformFilters, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_beanstalk.types.platform_filter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_beanstalk.types.platform_filter._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
