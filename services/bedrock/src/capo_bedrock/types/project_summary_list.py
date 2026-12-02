"""Generated from Smithy shape ``com.amazonaws.bedrock#ProjectSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.project_summary

ProjectSummaryList: TypeAlias = list[
    "capo_bedrock.types.project_summary.ProjectSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ProjectSummaryList) -> list:
    import capo_bedrock.types.project_summary

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.project_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ProjectSummaryList:
    import capo_bedrock.types.project_summary

    out: ProjectSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.project_summary.deserialize_json(item))
    return out


def redact_sensitive(value: ProjectSummaryList) -> list[Any]:
    import capo_bedrock.types.project_summary

    return [capo_bedrock.types.project_summary.redact_sensitive(item) for item in value]
