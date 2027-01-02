"""Generated from Smithy shape ``com.amazonaws.networkmanager#SiteList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.site

SiteList: TypeAlias = list["capo_networkmanager.types.site.Site"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SiteList:
    import capo_networkmanager.types.site

    out: SiteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_networkmanager.types.site._deserialize_json(item))
    return out


def _redact_sensitive(value: SiteList) -> list[Any]:
    import capo_networkmanager.types.site

    return [capo_networkmanager.types.site._redact_sensitive(item) for item in value]
