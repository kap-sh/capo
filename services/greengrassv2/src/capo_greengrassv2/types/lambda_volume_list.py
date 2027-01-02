"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaVolumeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.lambda_volume_mount

LambdaVolumeList: TypeAlias = list[
    "capo_greengrassv2.types.lambda_volume_mount.LambdaVolumeMount"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaVolumeList) -> list:
    import capo_greengrassv2.types.lambda_volume_mount

    out: list = []
    for item in value:
        out.append(capo_greengrassv2.types.lambda_volume_mount._serialize_json(item))
    return out
