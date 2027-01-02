"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.domain_name

DomainNameList: TypeAlias = list["capo_opensearch.types.domain_name.DomainName"]


# --- restJson1 ser/de ---
def _serialize_json(value: DomainNameList) -> list:
    return list(value)
