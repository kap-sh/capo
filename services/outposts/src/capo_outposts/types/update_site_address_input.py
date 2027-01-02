"""Generated from Smithy shape ``com.amazonaws.outposts#UpdateSiteAddressInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.address
    import capo_outposts.types.address_type
    import capo_outposts.types.site_id


class UpdateSiteAddressInput(TypedDict, closed=True):
    site_id: "capo_outposts.types.site_id.SiteId"
    """<p> The ID or the Amazon Resource Name (ARN) of the site. </p>"""
    address_type: "capo_outposts.types.address_type.AddressType"
    """<p> The type of the address. </p>"""
    address: "capo_outposts.types.address.Address"
    """<p> The address for the site. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSiteAddressInput) -> dict:
    out: dict = {}
    import capo_outposts.types.address_type

    out["AddressType"] = capo_outposts.types.address_type._serialize_json(
        value["address_type"]
    )
    import capo_outposts.types.address

    out["Address"] = capo_outposts.types.address._serialize_json(value["address"])
    return out


def _redact_sensitive(value: UpdateSiteAddressInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "address" in value:
        out["address"] = "*** Sensitive Data Redacted ***"
    return out
