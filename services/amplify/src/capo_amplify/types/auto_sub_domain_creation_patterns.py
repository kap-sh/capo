"""Generated from Smithy shape ``com.amazonaws.amplify#AutoSubDomainCreationPatterns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplify.types.auto_sub_domain_creation_pattern

AutoSubDomainCreationPatterns: TypeAlias = list[
    "capo_amplify.types.auto_sub_domain_creation_pattern.AutoSubDomainCreationPattern"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AutoSubDomainCreationPatterns) -> list:
    return list(value)


def _deserialize_json(data: list) -> AutoSubDomainCreationPatterns:
    return [item for item in data if item is not None]
