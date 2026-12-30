"""Generated from Smithy shape ``com.amazonaws.iotsitewise#PortalSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.portal_summary

PortalSummaries: TypeAlias = list["capo_iotsitewise.types.portal_summary.PortalSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> PortalSummaries:
    import capo_iotsitewise.types.portal_summary

    out: PortalSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.portal_summary.deserialize_json(item))
    return out
