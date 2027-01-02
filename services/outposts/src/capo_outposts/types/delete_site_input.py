"""Generated from Smithy shape ``com.amazonaws.outposts#DeleteSiteInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.site_id


class DeleteSiteInput(TypedDict, closed=True):
    site_id: "capo_outposts.types.site_id.SiteId"
    """<p> The ID or the Amazon Resource Name (ARN) of the site. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSiteInput) -> dict:
    out: dict = {}
    return out
