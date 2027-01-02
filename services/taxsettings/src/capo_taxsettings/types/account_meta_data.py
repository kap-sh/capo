"""Generated from Smithy shape ``com.amazonaws.taxsettings#AccountMetaData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_name
    import capo_taxsettings.types.address
    import capo_taxsettings.types.address_role_map
    import capo_taxsettings.types.address_role_type
    import capo_taxsettings.types.seller


class AccountMetaData(TypedDict, closed=True):
    account_name: NotRequired["capo_taxsettings.types.account_name.AccountName"]
    """<p> The Amazon Web Services accounts name. </p>"""
    seller: NotRequired["capo_taxsettings.types.seller.Seller"]
    """<p> Seller information associated with the account. </p>"""
    address: NotRequired["capo_taxsettings.types.address.Address"]
    address_type: NotRequired[
        "capo_taxsettings.types.address_role_type.AddressRoleType"
    ]
    """<p> The type of address associated with the legal profile. </p>"""
    address_role_map: NotRequired[
        "capo_taxsettings.types.address_role_map.AddressRoleMap"
    ]
    """<p> Address roles associated with the account containing country code information. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountMetaData:
    out: AccountMetaData = {}  # type: ignore[typeddict-item]
    if data.get("accountName") is not None:
        out["account_name"] = data["accountName"]
    if data.get("seller") is not None:
        out["seller"] = data["seller"]
    if data.get("address") is not None:
        import capo_taxsettings.types.address

        out["address"] = capo_taxsettings.types.address._deserialize_json(
            data["address"]
        )
    if data.get("addressType") is not None:
        import capo_taxsettings.types.address_role_type

        out["address_type"] = (
            capo_taxsettings.types.address_role_type._deserialize_json(
                data["addressType"]
            )
        )
    if data.get("addressRoleMap") is not None:
        import capo_taxsettings.types.address_role_map

        out["address_role_map"] = (
            capo_taxsettings.types.address_role_map._deserialize_json(
                data["addressRoleMap"]
            )
        )
    return out
