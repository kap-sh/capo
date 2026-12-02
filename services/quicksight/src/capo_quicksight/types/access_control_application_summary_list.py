"""Generated from Smithy shape ``com.amazonaws.quicksight#AccessControlApplicationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application_summary

AccessControlApplicationSummaryList: TypeAlias = list[
    "capo_quicksight.types.access_control_application_summary.AccessControlApplicationSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: AccessControlApplicationSummaryList) -> list:
    import capo_quicksight.types.access_control_application_summary

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.access_control_application_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> AccessControlApplicationSummaryList:
    import capo_quicksight.types.access_control_application_summary

    out: AccessControlApplicationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.access_control_application_summary.deserialize_json(
                item
            )
        )
    return out
