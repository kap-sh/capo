"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ProgramList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.program

ProgramList: TypeAlias = list["capo_partnercentral_channel.types.program.Program"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ProgramList) -> list:
    import capo_partnercentral_channel.types.program

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_channel.types.program._serialize_aws_json_1_0(item)
        )
    return out
