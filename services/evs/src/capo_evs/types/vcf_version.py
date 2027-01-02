"""Generated from Smithy shape ``com.amazonaws.evs#VcfVersion``."""

from typing import Literal, TypeAlias, cast

VcfVersion: TypeAlias = Literal[
    "VCF-5.2.1",
    "VCF-5.2.2",
    "SELF_DEPLOYED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VcfVersion) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> VcfVersion:
    return cast(VcfVersion, data)
