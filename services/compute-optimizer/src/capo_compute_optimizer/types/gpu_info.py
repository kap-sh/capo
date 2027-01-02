"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#GpuInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.gpus


class GpuInfo(TypedDict, closed=True):
    gpus: NotRequired["capo_compute_optimizer.types.gpus.Gpus"]
    """<p> Describes the GPU accelerators for the instance type. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GpuInfo:
    out: GpuInfo = {}  # type: ignore[typeddict-item]
    if data.get("gpus") is not None:
        import capo_compute_optimizer.types.gpus

        out["gpus"] = capo_compute_optimizer.types.gpus._deserialize_aws_json_1_0(
            data["gpus"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GpuInfo:
    out: GpuInfo = {}  # type: ignore[typeddict-item]
    if data.get("gpus") is not None:
        import capo_compute_optimizer.types.gpus

        out["gpus"] = capo_compute_optimizer.types.gpus._deserialize_cbor(data["gpus"])
    return out
