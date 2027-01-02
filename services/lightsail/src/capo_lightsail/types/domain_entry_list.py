"""Generated from Smithy shape ``com.amazonaws.lightsail#DomainEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.domain_entry

DomainEntryList: TypeAlias = list["capo_lightsail.types.domain_entry.DomainEntry"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DomainEntryList:
    import capo_lightsail.types.domain_entry

    out: DomainEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.domain_entry._deserialize_aws_json_1_1(item))
    return out
