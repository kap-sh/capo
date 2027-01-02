"""Generated from Smithy shape ``com.amazonaws.route53domains#OperationTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route_53_domains.types.operation_type

OperationTypeList: TypeAlias = list[
    "capo_route_53_domains.types.operation_type.OperationType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OperationTypeList) -> list:
    import capo_route_53_domains.types.operation_type

    out: list = []
    for item in value:
        out.append(
            capo_route_53_domains.types.operation_type._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OperationTypeList) -> list:
    import capo_route_53_domains.types.operation_type

    out: list = []
    for item in value:
        out.append(capo_route_53_domains.types.operation_type._serialize_cbor(item))
    return out
