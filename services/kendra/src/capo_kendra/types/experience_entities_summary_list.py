"""Generated from Smithy shape ``com.amazonaws.kendra#ExperienceEntitiesSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.experience_entities_summary

ExperienceEntitiesSummaryList: TypeAlias = list[
    "capo_kendra.types.experience_entities_summary.ExperienceEntitiesSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExperienceEntitiesSummaryList:
    import capo_kendra.types.experience_entities_summary

    out: ExperienceEntitiesSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.experience_entities_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


def _redact_sensitive(value: ExperienceEntitiesSummaryList) -> list[Any]:
    import capo_kendra.types.experience_entities_summary

    return [
        capo_kendra.types.experience_entities_summary._redact_sensitive(item)
        for item in value
    ]
