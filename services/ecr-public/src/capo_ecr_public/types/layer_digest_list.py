"""Generated from Smithy shape ``com.amazonaws.ecrpublic#LayerDigestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.layer_digest

LayerDigestList: TypeAlias = list["capo_ecr_public.types.layer_digest.LayerDigest"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LayerDigestList) -> list:
    return list(value)
