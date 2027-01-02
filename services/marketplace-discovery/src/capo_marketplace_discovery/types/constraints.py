"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#Constraints``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.rate_card_constraint_type


class Constraints(TypedDict, closed=True):
    multiple_dimension_selection: "capo_marketplace_discovery.types.rate_card_constraint_type.RateCardConstraintType"
    """<p>Specifies whether you can select multiple dimensions. This field has one of the following values:</p> <dl> <dt>Allowed</dt> <dd> <p>You can select more than one dimension.</p> </dd> <dt>Disallowed</dt> <dd> <p>You can select only one dimension.</p> </dd> </dl>"""
    quantity_configuration: "capo_marketplace_discovery.types.rate_card_constraint_type.RateCardConstraintType"
    """<p>Specifies whether you can configure quantities. This field has one of the following values:</p> <dl> <dt>Allowed</dt> <dd> <p>You can set the quantity of each dimension.</p> </dd> <dt>Disallowed</dt> <dd> <p>You cannot change the quantity.</p> </dd> </dl>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Constraints:
    out: Constraints = {}  # type: ignore[typeddict-item]
    if data.get("multipleDimensionSelection") is not None:
        import capo_marketplace_discovery.types.rate_card_constraint_type

        out["multiple_dimension_selection"] = (
            capo_marketplace_discovery.types.rate_card_constraint_type._deserialize_json(
                data["multipleDimensionSelection"]
            )
        )
    else:
        import typing

        out["multiple_dimension_selection"] = typing.cast(
            "capo_marketplace_discovery.types.rate_card_constraint_type.RateCardConstraintType",
            "",
        )
    if data.get("quantityConfiguration") is not None:
        import capo_marketplace_discovery.types.rate_card_constraint_type

        out["quantity_configuration"] = (
            capo_marketplace_discovery.types.rate_card_constraint_type._deserialize_json(
                data["quantityConfiguration"]
            )
        )
    else:
        import typing

        out["quantity_configuration"] = typing.cast(
            "capo_marketplace_discovery.types.rate_card_constraint_type.RateCardConstraintType",
            "",
        )
    return out
