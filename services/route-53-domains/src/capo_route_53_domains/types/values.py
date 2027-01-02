"""Generated from Smithy shape ``com.amazonaws.route53domains#Values``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route_53_domains.types.value

Values: TypeAlias = list["capo_route_53_domains.types.value.Value"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Values) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Values) -> list:
    return list(value)
