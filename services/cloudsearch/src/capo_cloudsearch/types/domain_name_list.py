"""Generated from Smithy shape ``com.amazonaws.cloudsearch#DomainNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name

DomainNameList: TypeAlias = list["capo_cloudsearch.types.domain_name.DomainName"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DomainNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: DomainNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
