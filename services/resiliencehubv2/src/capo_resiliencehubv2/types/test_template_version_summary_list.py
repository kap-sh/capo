"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_version_summary

TestTemplateVersionSummaryList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_template_version_summary.TestTemplateVersionSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: TestTemplateVersionSummaryList) -> list:
    import capo_resiliencehubv2.types.test_template_version_summary

    out: list = []
    for item in value:
        out.append(
            capo_resiliencehubv2.types.test_template_version_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> TestTemplateVersionSummaryList:
    import capo_resiliencehubv2.types.test_template_version_summary

    out: TestTemplateVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.test_template_version_summary.deserialize_json(
                item
            )
        )
    return out
