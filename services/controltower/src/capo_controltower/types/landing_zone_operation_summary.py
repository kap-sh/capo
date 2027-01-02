"""Generated from Smithy shape ``com.amazonaws.controltower#LandingZoneOperationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.landing_zone_operation_status
    import capo_controltower.types.landing_zone_operation_type
    import capo_controltower.types.operation_identifier


class LandingZoneOperationSummary(TypedDict, closed=True):
    operation_type: NotRequired[
        "capo_controltower.types.landing_zone_operation_type.LandingZoneOperationType"
    ]
    """<p>The type of the landing zone operation.</p>"""
    operation_identifier: NotRequired[
        "capo_controltower.types.operation_identifier.OperationIdentifier"
    ]
    """<p>The <code>operationIdentifier</code> of the landing zone operation.</p>"""
    status: NotRequired[
        "capo_controltower.types.landing_zone_operation_status.LandingZoneOperationStatus"
    ]
    """<p>The status of the landing zone operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LandingZoneOperationSummary:
    out: LandingZoneOperationSummary = {}  # type: ignore[typeddict-item]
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
    return out
