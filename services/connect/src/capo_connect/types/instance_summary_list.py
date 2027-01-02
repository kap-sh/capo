"""Generated from Smithy shape ``com.amazonaws.connect#InstanceSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.instance_summary

InstanceSummaryList: TypeAlias = list[
    "capo_connect.types.instance_summary.InstanceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InstanceSummaryList:
    import capo_connect.types.instance_summary

    out: InstanceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.instance_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: InstanceSummaryList) -> list[Any]:
    import capo_connect.types.instance_summary

    return [
        capo_connect.types.instance_summary._redact_sensitive(item) for item in value
    ]
