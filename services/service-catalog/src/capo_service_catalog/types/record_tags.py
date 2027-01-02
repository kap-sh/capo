"""Generated from Smithy shape ``com.amazonaws.servicecatalog#RecordTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.record_tag

RecordTags: TypeAlias = list["capo_service_catalog.types.record_tag.RecordTag"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RecordTags:
    import capo_service_catalog.types.record_tag

    out: RecordTags = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.record_tag._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> RecordTags:
    import capo_service_catalog.types.record_tag

    out: RecordTags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_service_catalog.types.record_tag._deserialize_cbor(item))
    return out
