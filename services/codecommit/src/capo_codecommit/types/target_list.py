"""Generated from Smithy shape ``com.amazonaws.codecommit#TargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.target

TargetList: TypeAlias = list["capo_codecommit.types.target.Target"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TargetList) -> list:
    import capo_codecommit.types.target

    out: list = []
    for item in value:
        out.append(capo_codecommit.types.target._serialize_aws_json_1_1(item))
    return out
