"""Generated from Smithy shape ``com.amazonaws.controltower#LandingZoneOperationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_operation_status
    import capo_controltower.types.landing_zone_operation_type
    import capo_controltower.types.operation_identifier
    import capo_controltower.types.timestamp


class LandingZoneOperationDetail(TypedDict, closed=True):
    operation_type: NotRequired[
        "capo_controltower.types.landing_zone_operation_type.LandingZoneOperationType"
    ]
    """<p>The landing zone operation type. </p> <p>Valid values:</p> <ul> <li> <p> <code>DELETE</code>: The <code>DeleteLandingZone</code> operation. </p> </li> <li> <p> <code>CREATE</code>: The <code>CreateLandingZone</code> operation. </p> </li> <li> <p> <code>UPDATE</code>: The <code>UpdateLandingZone</code> operation. </p> </li> <li> <p> <code>RESET</code>: The <code>ResetLandingZone</code> operation. </p> </li> </ul>"""
    operation_identifier: NotRequired[
        "capo_controltower.types.operation_identifier.OperationIdentifier"
    ]
    """<p>The <code>operationIdentifier</code> of the landing zone operation.</p>"""
    status: NotRequired[
        "capo_controltower.types.landing_zone_operation_status.LandingZoneOperationStatus"
    ]
    """<p>Valid values:</p> <ul> <li> <p> <code>SUCCEEDED</code>: The landing zone operation succeeded. </p> </li> <li> <p> <code>IN_PROGRESS</code>: The landing zone operation is in progress. </p> </li> <li> <p> <code>FAILED</code>: The landing zone operation failed. </p> </li> </ul>"""
    start_time: NotRequired["capo_controltower.types.timestamp.Timestamp"]
    """<p>The landing zone operation start time.</p>"""
    end_time: NotRequired["capo_controltower.types.timestamp.Timestamp"]
    """<p>The landing zone operation end time.</p>"""
    status_message: NotRequired["str"]
    """<p>If the operation result is FAILED, this string contains a message explaining why the operation failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LandingZoneOperationDetail:
    out: LandingZoneOperationDetail = {}  # type: ignore[typeddict-item]
    if data.get("operationType") is not None:
        import capo_controltower.types.landing_zone_operation_type

        out["operation_type"] = (
            capo_controltower.types.landing_zone_operation_type._deserialize_json(
                data["operationType"]
            )
        )
    if data.get("operationIdentifier") is not None:
        out["operation_identifier"] = data["operationIdentifier"]
    if data.get("status") is not None:
        import capo_controltower.types.landing_zone_operation_status

        out["status"] = (
            capo_controltower.types.landing_zone_operation_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("startTime") is not None:
        import capo_controltower.types.timestamp

        out["start_time"] = capo_controltower.types.timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_controltower.types.timestamp

        out["end_time"] = capo_controltower.types.timestamp._deserialize_json(
            data["endTime"]
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    return out
