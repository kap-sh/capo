"""Generated from Smithy shape ``com.amazonaws.coda#DelegationCapabilityList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.delegation_capability

DelegationCapabilityList: TypeAlias = list[
    "capo_coda.types.delegation_capability.DelegationCapability"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DelegationCapabilityList:
    import capo_coda.types.delegation_capability

    out: DelegationCapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.delegation_capability._deserialize_aws_json_1_0(item)
        )
    return out


def _redact_sensitive(value: DelegationCapabilityList) -> list[Any]:
    import capo_coda.types.delegation_capability

    return [
        capo_coda.types.delegation_capability._redact_sensitive(item) for item in value
    ]
