"""Generated from Smithy shape ``com.amazonaws.sesv2#ImportDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.contact_list_destination
    import capo_sesv2.types.suppression_list_destination


class ImportDestination(TypedDict, closed=True):
    suppression_list_destination: NotRequired[
        "capo_sesv2.types.suppression_list_destination.SuppressionListDestination"
    ]
    """<p>An object that contains the action of the import job towards suppression list.</p>"""
    contact_list_destination: NotRequired[
        "capo_sesv2.types.contact_list_destination.ContactListDestination"
    ]
    """<p>An object that contains the action of the import job towards a contact list.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImportDestination) -> dict:
    out: dict = {}
    if "suppression_list_destination" in value:
        import capo_sesv2.types.suppression_list_destination

        out["SuppressionListDestination"] = (
            capo_sesv2.types.suppression_list_destination._serialize_json(
                value["suppression_list_destination"]
            )
        )
    if "contact_list_destination" in value:
        import capo_sesv2.types.contact_list_destination

        out["ContactListDestination"] = (
            capo_sesv2.types.contact_list_destination._serialize_json(
                value["contact_list_destination"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ImportDestination:
    out: ImportDestination = {}  # type: ignore[typeddict-item]
    if data.get("SuppressionListDestination") is not None:
        import capo_sesv2.types.suppression_list_destination

        out["suppression_list_destination"] = (
            capo_sesv2.types.suppression_list_destination._deserialize_json(
                data["SuppressionListDestination"]
            )
        )
    if data.get("ContactListDestination") is not None:
        import capo_sesv2.types.contact_list_destination

        out["contact_list_destination"] = (
            capo_sesv2.types.contact_list_destination._deserialize_json(
                data["ContactListDestination"]
            )
        )
    return out
