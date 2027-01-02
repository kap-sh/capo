"""Generated from Smithy shape ``com.amazonaws.apiportal#PortalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.portal_summary

PortalList: TypeAlias = list["capo_apiportal.types.portal_summary.PortalSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PortalList:
    import capo_apiportal.types.portal_summary

    out: PortalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_apiportal.types.portal_summary._deserialize_json(item))
    return out
