"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackComplianceScores``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_compliance_score

ConformancePackComplianceScores: TypeAlias = list[
    "capo_config_service.types.conformance_pack_compliance_score.ConformancePackComplianceScore"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConformancePackComplianceScores:
    import capo_config_service.types.conformance_pack_compliance_score

    out: ConformancePackComplianceScores = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.conformance_pack_compliance_score._deserialize_aws_json_1_1(
                item
            )
        )
    return out
