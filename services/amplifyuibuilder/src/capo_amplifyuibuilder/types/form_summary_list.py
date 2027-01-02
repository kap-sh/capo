"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FormSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.form_summary

FormSummaryList: TypeAlias = list[
    "capo_amplifyuibuilder.types.form_summary.FormSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FormSummaryList:
    import capo_amplifyuibuilder.types.form_summary

    out: FormSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.form_summary._deserialize_json(item))
    return out
