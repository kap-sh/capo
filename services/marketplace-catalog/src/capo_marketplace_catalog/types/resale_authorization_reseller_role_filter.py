"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ResaleAuthorizationResellerRoleFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.resale_authorization_reseller_role_filter_value_list


class ResaleAuthorizationResellerRoleFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.resale_authorization_reseller_role_filter_value_list.ResaleAuthorizationResellerRoleFilterValueList"
    ]
    """<p>Allows filtering on the <code>ResellerRole</code> of a ResaleAuthorization with list input.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResaleAuthorizationResellerRoleFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.resale_authorization_reseller_role_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.resale_authorization_reseller_role_filter_value_list._serialize_json(
                value["value_list"]
            )
        )
    return out
