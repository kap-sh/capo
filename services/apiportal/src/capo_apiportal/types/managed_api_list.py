"""Generated from Smithy shape ``com.amazonaws.apiportal#ManagedApiList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.managed_api_summary

ManagedApiList: TypeAlias = list[
    "capo_apiportal.types.managed_api_summary.ManagedApiSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: ManagedApiList) -> list:
    import capo_apiportal.types.managed_api_summary

    out: list = []
    for item in value:
        out.append(capo_apiportal.types.managed_api_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> ManagedApiList:
    import capo_apiportal.types.managed_api_summary

    out: ManagedApiList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.managed_api_summary.deserialize_json(item))
    return out
