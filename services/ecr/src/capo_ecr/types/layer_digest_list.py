"""Generated from Smithy shape ``com.amazonaws.ecr#LayerDigestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.layer_digest

LayerDigestList: TypeAlias = list["capo_ecr.types.layer_digest.LayerDigest"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LayerDigestList) -> list:
    return list(value)
