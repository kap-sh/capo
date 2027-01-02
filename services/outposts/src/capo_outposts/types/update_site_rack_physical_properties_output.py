"""Generated from Smithy shape ``com.amazonaws.outposts#UpdateSiteRackPhysicalPropertiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.site


class UpdateSiteRackPhysicalPropertiesOutput(TypedDict, closed=True):
    site: NotRequired["capo_outposts.types.site.Site"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSiteRackPhysicalPropertiesOutput:
    out: UpdateSiteRackPhysicalPropertiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Site") is not None:
        import capo_outposts.types.site

        out["site"] = capo_outposts.types.site._deserialize_json(data["Site"])
    return out
