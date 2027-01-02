"""Generated from Smithy shape ``com.amazonaws.iot#UpdateAuditSuppressionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_name
    import capo_iot.types.audit_description
    import capo_iot.types.resource_identifier
    import capo_iot.types.suppress_indefinitely
    import capo_iot.types.timestamp


class UpdateAuditSuppressionRequest(TypedDict, closed=True):
    check_name: "capo_iot.types.audit_check_name.AuditCheckName"
    resource_identifier: "capo_iot.types.resource_identifier.ResourceIdentifier"
    expiration_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The expiration date (epoch timestamp in seconds) that you want the suppression to adhere to. </p>"""
    suppress_indefinitely: NotRequired[
        "capo_iot.types.suppress_indefinitely.SuppressIndefinitely"
    ]
    """<p> Indicates whether a suppression should exist indefinitely or not. </p>"""
    description: NotRequired["capo_iot.types.audit_description.AuditDescription"]
    """<p> The description of the audit suppression. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAuditSuppressionRequest) -> dict:
    out: dict = {}
    out["checkName"] = value["check_name"]
    import capo_iot.types.resource_identifier

    out["resourceIdentifier"] = capo_iot.types.resource_identifier._serialize_json(
        value["resource_identifier"]
    )
    if "expiration_date" in value:
        import capo_iot.types.timestamp

        out["expirationDate"] = capo_iot.types.timestamp._serialize_json(
            value["expiration_date"]
        )
    if "suppress_indefinitely" in value:
        out["suppressIndefinitely"] = value["suppress_indefinitely"]
    if "description" in value:
        out["description"] = value["description"]
    return out
