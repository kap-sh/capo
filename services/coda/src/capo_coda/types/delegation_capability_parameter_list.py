"""Generated from Smithy shape ``com.amazonaws.coda#DelegationCapabilityParameterList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.delegation_capability_parameter

DelegationCapabilityParameterList: TypeAlias = list[
    "capo_coda.types.delegation_capability_parameter.DelegationCapabilityParameter"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: DelegationCapabilityParameterList) -> list:
    import capo_coda.types.delegation_capability_parameter

    out: list = []
    for item in value:
        out.append(
            capo_coda.types.delegation_capability_parameter.serialize_aws_json_1_0(item)
        )
    return out


def deserialize_aws_json_1_0(data: list) -> DelegationCapabilityParameterList:
    import capo_coda.types.delegation_capability_parameter

    out: DelegationCapabilityParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_coda.types.delegation_capability_parameter.deserialize_aws_json_1_0(
                item
            )
        )
    return out


def redact_sensitive(value: DelegationCapabilityParameterList) -> list[Any]:
    import capo_coda.types.delegation_capability_parameter

    return [
        capo_coda.types.delegation_capability_parameter.redact_sensitive(item)
        for item in value
    ]
