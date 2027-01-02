"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#VersionLabels``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.version_label

VersionLabels: TypeAlias = list[
    "capo_elastic_beanstalk.types.version_label.VersionLabel"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: VersionLabels, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: VersionLabels, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
