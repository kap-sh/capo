"""Generated from Smithy shape ``com.amazonaws.servicecatalog#AddTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.tag

AddTags: TypeAlias = list["capo_service_catalog.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddTags) -> list:
    import capo_service_catalog.types.tag

    out: list = []
    for item in value:
        out.append(capo_service_catalog.types.tag._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AddTags) -> list:
    import capo_service_catalog.types.tag

    out: list = []
    for item in value:
        out.append(capo_service_catalog.types.tag._serialize_cbor(item))
    return out
