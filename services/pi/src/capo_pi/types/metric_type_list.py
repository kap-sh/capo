"""Generated from Smithy shape ``com.amazonaws.pi#MetricTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.sanitized_string

MetricTypeList: TypeAlias = list["capo_pi.types.sanitized_string.SanitizedString"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricTypeList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MetricTypeList) -> list:
    return list(value)
