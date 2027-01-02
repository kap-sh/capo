"""Generated from Smithy shape ``com.amazonaws.outposts#siteListDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_outposts.types.site

siteListDefinition: TypeAlias = list["capo_outposts.types.site.Site"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> siteListDefinition:
    import capo_outposts.types.site

    out: siteListDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_outposts.types.site._deserialize_json(item))
    return out
