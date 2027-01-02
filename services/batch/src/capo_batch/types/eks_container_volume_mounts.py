"""Generated from Smithy shape ``com.amazonaws.batch#EksContainerVolumeMounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.eks_container_volume_mount

EksContainerVolumeMounts: TypeAlias = list[
    "capo_batch.types.eks_container_volume_mount.EksContainerVolumeMount"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EksContainerVolumeMounts) -> list:
    import capo_batch.types.eks_container_volume_mount

    out: list = []
    for item in value:
        out.append(capo_batch.types.eks_container_volume_mount._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EksContainerVolumeMounts:
    import capo_batch.types.eks_container_volume_mount

    out: EksContainerVolumeMounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.eks_container_volume_mount._deserialize_json(item))
    return out
