"""Generated from Smithy shape ``com.amazonaws.voiceid#DomainSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_voice_id.types.domain_summary

DomainSummaries: TypeAlias = list["capo_voice_id.types.domain_summary.DomainSummary"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DomainSummaries:
    import capo_voice_id.types.domain_summary

    out: DomainSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_voice_id.types.domain_summary._deserialize_aws_json_1_0(item))
    return out


def _redact_sensitive(value: DomainSummaries) -> list[Any]:
    import capo_voice_id.types.domain_summary

    return [
        capo_voice_id.types.domain_summary._redact_sensitive(item) for item in value
    ]
