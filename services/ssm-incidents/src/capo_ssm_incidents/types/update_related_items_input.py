"""Generated from Smithy shape ``com.amazonaws.ssmincidents#UpdateRelatedItemsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_incidents.types.arn
    import capo_ssm_incidents.types.client_token
    import capo_ssm_incidents.types.related_items_update


class UpdateRelatedItemsInput(TypedDict, closed=True):
    client_token: NotRequired["capo_ssm_incidents.types.client_token.ClientToken"]
    """<p>A token that ensures that a client calls the operation only once with the specified details.</p>"""
    incident_record_arn: "capo_ssm_incidents.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the incident record that contains the related items that you update.</p>"""
    related_items_update: (
        "capo_ssm_incidents.types.related_items_update.RelatedItemsUpdate"
    )
    """<p>Details about the item that you are add to, or delete from, an incident.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateRelatedItemsInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["incidentRecordArn"] = value["incident_record_arn"]
    import capo_ssm_incidents.types.related_items_update

    out["relatedItemsUpdate"] = (
        capo_ssm_incidents.types.related_items_update._serialize_json(
            value["related_items_update"]
        )
    )
    return out
