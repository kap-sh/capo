"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#CpuVendorArchitectures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer.types.cpu_vendor_architecture

CpuVendorArchitectures: TypeAlias = list[
    "capo_compute_optimizer.types.cpu_vendor_architecture.CpuVendorArchitecture"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CpuVendorArchitectures) -> list:
    import capo_compute_optimizer.types.cpu_vendor_architecture

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.cpu_vendor_architecture._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> CpuVendorArchitectures:
    import capo_compute_optimizer.types.cpu_vendor_architecture

    out: CpuVendorArchitectures = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.cpu_vendor_architecture._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CpuVendorArchitectures) -> list:
    import capo_compute_optimizer.types.cpu_vendor_architecture

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer.types.cpu_vendor_architecture._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> CpuVendorArchitectures:
    import capo_compute_optimizer.types.cpu_vendor_architecture

    out: CpuVendorArchitectures = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer.types.cpu_vendor_architecture._deserialize_cbor(item)
        )
    return out
