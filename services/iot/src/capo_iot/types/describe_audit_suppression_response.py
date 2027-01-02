"""Generated from Smithy shape ``com.amazonaws.iot#DescribeAuditSuppressionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_check_name
    import capo_iot.types.audit_description
    import capo_iot.types.resource_identifier
    import capo_iot.types.suppress_indefinitely
    import capo_iot.types.timestamp


class DescribeAuditSuppressionResponse(TypedDict, closed=True):
    check_name: NotRequired["capo_iot.types.audit_check_name.AuditCheckName"]
    resource_identifier: NotRequired[
        "capo_iot.types.resource_identifier.ResourceIdentifier"
    ]
    expiration_date: NotRequired["capo_iot.types.timestamp.Timestamp"]
    """<p> The epoch timestamp in seconds at which this suppression expires. </p>"""
    suppress_indefinitely: NotRequired[
        "capo_iot.types.suppress_indefinitely.SuppressIndefinitely"
    ]
    """<p> Indicates whether a suppression should exist indefinitely or not. </p>"""
    description: NotRequired["capo_iot.types.audit_description.AuditDescription"]
    """<p> The description of the audit suppression. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeAuditSuppressionResponse:
    out: DescribeAuditSuppressionResponse = {}  # type: ignore[typeddict-item]
    if data.get("checkName") is not None:
        out["check_name"] = data["checkName"]
    if data.get("resourceIdentifier") is not None:
        import capo_iot.types.resource_identifier

        out["resource_identifier"] = (
            capo_iot.types.resource_identifier._deserialize_json(
                data["resourceIdentifier"]
            )
        )
    if data.get("expirationDate") is not None:
        import capo_iot.types.timestamp

        out["expiration_date"] = capo_iot.types.timestamp._deserialize_json(
            data["expirationDate"]
        )
    if data.get("suppressIndefinitely") is not None:
        out["suppress_indefinitely"] = data["suppressIndefinitely"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
