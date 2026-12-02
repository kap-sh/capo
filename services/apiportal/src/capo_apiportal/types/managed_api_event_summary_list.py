"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiEventSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_event_summary

ManagedApiEventSummaryList: TypeAlias = list[
    "capo_apiportal.types.managed_api_event_summary.ManagedApiEventSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ManagedApiEventSummaryList) -> list:
    import capo_apiportal.types.managed_api_event_summary

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.managed_api_event_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ManagedApiEventSummaryList:
    import capo_apiportal.types.managed_api_event_summary

    out: ManagedApiEventSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_apiportal.types.managed_api_event_summary.deserialize_json(item)
        )
    return out
