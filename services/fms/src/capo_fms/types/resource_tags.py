"""Generated from Smithy shape ``com.amazonaws.fms#ResourceTags``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.resource_tag

ResourceTags: TypeAlias = list["capo_fms.types.resource_tag.ResourceTag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceTags) -> list:
    import capo_fms.types.resource_tag

    out: list = []
    for item in value:
        out.append(capo_fms.types.resource_tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ResourceTags:
    import capo_fms.types.resource_tag

    out: ResourceTags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.resource_tag._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceTags) -> list:
    import capo_fms.types.resource_tag

    out: list = []
    for item in value:
        out.append(capo_fms.types.resource_tag._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ResourceTags:
    import capo_fms.types.resource_tag

    out: ResourceTags = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fms.types.resource_tag._deserialize_cbor(item))
    return out
