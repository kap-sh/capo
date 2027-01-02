"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateVersionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_version_summary

TestTemplateVersionSummaryList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_template_version_summary.TestTemplateVersionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TestTemplateVersionSummaryList:
    import capo_resiliencehubv2.types.test_template_version_summary

    out: TestTemplateVersionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.test_template_version_summary._deserialize_json(
                item
            )
        )
    return out
