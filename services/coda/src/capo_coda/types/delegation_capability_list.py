"""Generated from Smithy shape ``com.amazonaws.coda#DelegationCapabilityList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.delegation_capability

DelegationCapabilityList: TypeAlias = list[
    "capo_coda.types.delegation_capability.DelegationCapability"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationCapabilityList) -> list:
    import capo_coda.types.delegation_capability

    out: list = []
    for item in value:
        out.append(capo_coda.types.delegation_capability.serialize_aws_json_1_0(item))
    return out


def deserialize_aws_json_1_0(data: list) -> DelegationCapabilityList:
    import capo_coda.types.delegation_capability

    out: DelegationCapabilityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_coda.types.delegation_capability.deserialize_aws_json_1_0(item))
    return out


def redact_sensitive(value: DelegationCapabilityList) -> list[Any]:
    import capo_coda.types.delegation_capability

    return [
        capo_coda.types.delegation_capability.redact_sensitive(item) for item in value
    ]
