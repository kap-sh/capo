"""Generated from Smithy shape ``com.amazonaws.ecs#ManagedInstancesStorageConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_integer
    import capo_ecs.types.string
    import capo_ecs.types.task_volume_storage_gi_b


class ManagedInstancesStorageConfiguration(TypedDict, closed=True):
    storage_size_gi_b: NotRequired[
        "capo_ecs.types.task_volume_storage_gi_b.TaskVolumeStorageGiB"
    ]
    """<p>The size of the data volume, in GiB. If you don't specify a size, Amazon ECS uses 80 GiB.</p>"""
    volume_type: NotRequired["capo_ecs.types.string.String"]
    """<p>The EBS volume type of the data volume. This parameter maps 1:1 with the <code>VolumeType</code> parameter of the CreateVolume API. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html">CreateVolume</a> in the <i>Amazon EC2 API Reference</i> and <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ebs-volume-types.html">Amazon EBS volume types</a> in the <i>Amazon EC2 User Guide</i>.</p> <p>If you don't specify a volume type, Amazon ECS uses <code>gp3</code>.</p>"""
    iops: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The number of I/O operations per second (IOPS) to provision for the data volume. This parameter maps 1:1 with the <code>Iops</code> parameter of the CreateVolume API. The supported range depends on the volume type and size. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html">CreateVolume</a> in the <i>Amazon EC2 API Reference</i>.</p> <p>If you don't specify IOPS, Amazon EC2 uses the default for the volume type.</p>"""
    throughput_mi_bps: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The throughput to provision for the data volume, in MiB/s. This parameter maps 1:1 with the <code>Throughput</code> parameter of the CreateVolume API. The supported range depends on the volume type. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_CreateVolume.html">CreateVolume</a> in the <i>Amazon EC2 API Reference</i>.</p> <p>If you don't specify throughput, Amazon EC2 uses the default for the volume type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ManagedInstancesStorageConfiguration) -> dict:
    out: dict = {}
    if "storage_size_gi_b" in value:
        out["storageSizeGiB"] = value["storage_size_gi_b"]
    if "volume_type" in value:
        out["volumeType"] = value["volume_type"]
    if "iops" in value:
        out["iops"] = value["iops"]
    if "throughput_mi_bps" in value:
        out["throughputMiBps"] = value["throughput_mi_bps"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ManagedInstancesStorageConfiguration:
    out: ManagedInstancesStorageConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("storageSizeGiB") is not None:
        out["storage_size_gi_b"] = data["storageSizeGiB"]
    if data.get("volumeType") is not None:
        out["volume_type"] = data["volumeType"]
    if data.get("iops") is not None:
        out["iops"] = data["iops"]
    if data.get("throughputMiBps") is not None:
        out["throughput_mi_bps"] = data["throughputMiBps"]
    return out
