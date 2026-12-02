"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_summary

TrustedAccessProgramSummaries: TypeAlias = list[
    "capo_bedrock.types.trusted_access_program_summary.TrustedAccessProgramSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: TrustedAccessProgramSummaries) -> list:
    import capo_bedrock.types.trusted_access_program_summary

    out: list = []
    for item in value:
        out.append(
            capo_bedrock.types.trusted_access_program_summary.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> TrustedAccessProgramSummaries:
    import capo_bedrock.types.trusted_access_program_summary

    out: TrustedAccessProgramSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.trusted_access_program_summary.deserialize_json(item)
        )
    return out
