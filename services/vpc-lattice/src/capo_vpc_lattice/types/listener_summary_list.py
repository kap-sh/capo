"""Generated from Smithy shape ``com.amazonaws.vpclattice#ListenerSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.listener_summary

ListenerSummaryList: TypeAlias = list[
    "capo_vpc_lattice.types.listener_summary.ListenerSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListenerSummaryList:
    import capo_vpc_lattice.types.listener_summary

    out: ListenerSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_vpc_lattice.types.listener_summary._deserialize_json(item))
    return out
