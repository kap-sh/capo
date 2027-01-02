"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ApplicationNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.application_name

ApplicationNamesList: TypeAlias = list[
    "capo_elastic_beanstalk.types.application_name.ApplicationName"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ApplicationNamesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: ApplicationNamesList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
