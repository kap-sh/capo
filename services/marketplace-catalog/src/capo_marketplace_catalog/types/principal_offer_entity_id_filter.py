"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#PrincipalOfferEntityIdFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.principal_offer_entity_id_filter_value_list


class PrincipalOfferEntityIdFilter(TypedDict, closed=True):
    value_list: NotRequired[
        "capo_marketplace_catalog.types.principal_offer_entity_id_filter_value_list.PrincipalOfferEntityIdFilterValueList"
    ]
    """<p>Allows filtering on entity id of a principal offer with list input.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PrincipalOfferEntityIdFilter) -> dict:
    out: dict = {}
    if "value_list" in value:
        import capo_marketplace_catalog.types.principal_offer_entity_id_filter_value_list

        out["ValueList"] = (
            capo_marketplace_catalog.types.principal_offer_entity_id_filter_value_list.serialize_json(
                value["value_list"]
            )
        )
    return out


def deserialize_json(data: dict) -> PrincipalOfferEntityIdFilter:
    out: PrincipalOfferEntityIdFilter = {}  # type: ignore[typeddict-item]
    if data.get("ValueList") is not None:
        import capo_marketplace_catalog.types.principal_offer_entity_id_filter_value_list

        out["value_list"] = (
            capo_marketplace_catalog.types.principal_offer_entity_id_filter_value_list.deserialize_json(
                data["ValueList"]
            )
        )
    return out
