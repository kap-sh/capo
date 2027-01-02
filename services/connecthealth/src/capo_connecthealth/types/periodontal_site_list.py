"""Generated from Smithy shape ``com.amazonaws.connecthealth#PeriodontalSiteList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.periodontal_site

PeriodontalSiteList: TypeAlias = list[
    "capo_connecthealth.types.periodontal_site.PeriodontalSite"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PeriodontalSiteList:
    import capo_connecthealth.types.periodontal_site

    out: PeriodontalSiteList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connecthealth.types.periodontal_site._deserialize_json(item))
    return out


def _redact_sensitive(value: PeriodontalSiteList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
