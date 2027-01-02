"""Generated from Smithy shape ``com.amazonaws.taxsettings#TaxInheritanceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.account_id
    import capo_taxsettings.types.inheritance_obtained_reason


class TaxInheritanceDetails(TypedDict, closed=True):
    parent_entity_id: NotRequired["capo_taxsettings.types.account_id.AccountId"]
    """<p> Tax inheritance parent account information associated with the account. </p>"""
    inheritance_obtained_reason: NotRequired[
        "capo_taxsettings.types.inheritance_obtained_reason.InheritanceObtainedReason"
    ]
    """<p> Tax inheritance reason information associated with the account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaxInheritanceDetails:
    out: TaxInheritanceDetails = {}  # type: ignore[typeddict-item]
    if data.get("parentEntityId") is not None:
        out["parent_entity_id"] = data["parentEntityId"]
    if data.get("inheritanceObtainedReason") is not None:
        out["inheritance_obtained_reason"] = data["inheritanceObtainedReason"]
    return out
