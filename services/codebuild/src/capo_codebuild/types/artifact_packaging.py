"""Generated from Smithy shape ``com.amazonaws.codebuild#ArtifactPackaging``."""

from typing import Literal, TypeAlias, cast

ArtifactPackaging: TypeAlias = Literal[
    "NONE",
    "ZIP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ArtifactPackaging) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ArtifactPackaging:
    return cast(ArtifactPackaging, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ArtifactPackaging) -> str:
    return value


def _deserialize_cbor(data: str) -> ArtifactPackaging:
    return cast(ArtifactPackaging, data)
