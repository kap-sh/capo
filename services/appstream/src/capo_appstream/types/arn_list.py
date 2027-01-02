"""Generated from Smithy shape ``com.amazonaws.appstream#ArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appstream.types.arn

ArnList: TypeAlias = list["capo_appstream.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArnList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ArnList) -> list:
    return list(value)
