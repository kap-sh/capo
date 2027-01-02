"""Generated from Smithy shape ``com.amazonaws.interconnect#AttachPointDescriptorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_interconnect.types.attach_point_descriptor

AttachPointDescriptorList: TypeAlias = list[
    "capo_interconnect.types.attach_point_descriptor.AttachPointDescriptor"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AttachPointDescriptorList:
    import capo_interconnect.types.attach_point_descriptor

    out: AttachPointDescriptorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.attach_point_descriptor._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AttachPointDescriptorList:
    import capo_interconnect.types.attach_point_descriptor

    out: AttachPointDescriptorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_interconnect.types.attach_point_descriptor._deserialize_cbor(item)
        )
    return out
