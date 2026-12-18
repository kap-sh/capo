"""Generated from Smithy shape ``com.amazonaws.outposts#GetSiteAddressInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.address_type
    import capo_outposts.types.site_id


class GetSiteAddressInput(TypedDict, closed=True):
    site_id: "capo_outposts.types.site_id.SiteId"
    """<p> The ID or the Amazon Resource Name (ARN) of the site. </p>"""
    address_type: "capo_outposts.types.address_type.AddressType"
    """<p>The type of the address you request. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSiteAddressInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetSiteAddressInput:
    out: GetSiteAddressInput = {}  # type: ignore[typeddict-item]
    if data.get("SiteId") is not None:
        out["site_id"] = data["SiteId"]
    else:
        out["site_id"] = ""
    if data.get("AddressType") is not None:
        import capo_outposts.types.address_type

        out["address_type"] = capo_outposts.types.address_type.deserialize_json(
            data["AddressType"]
        )
    else:
        import typing

        out["address_type"] = typing.cast(
            "capo_outposts.types.address_type.AddressType", ""
        )
    return out
