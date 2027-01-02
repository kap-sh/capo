"""Generated from Smithy shape ``com.amazonaws.appsync#DomainNameConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.domain_name_config

DomainNameConfigs: TypeAlias = list[
    "capo_appsync.types.domain_name_config.DomainNameConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainNameConfigs:
    import capo_appsync.types.domain_name_config

    out: DomainNameConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.domain_name_config._deserialize_json(item))
    return out
