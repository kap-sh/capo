"""Generated from Smithy shape ``com.amazonaws.organizations#DelegatedServices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.delegated_service

DelegatedServices: TypeAlias = list[
    "capo_organizations.types.delegated_service.DelegatedService"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DelegatedServices:
    import capo_organizations.types.delegated_service

    out: DelegatedServices = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.delegated_service._deserialize_aws_json_1_1(item)
        )
    return out
