"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_summary

ComponentSummaryList: TypeAlias = list[
    "capo_amplifyuibuilder.types.component_summary.ComponentSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ComponentSummaryList:
    import capo_amplifyuibuilder.types.component_summary

    out: ComponentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifyuibuilder.types.component_summary.deserialize_json(item))
    return out
