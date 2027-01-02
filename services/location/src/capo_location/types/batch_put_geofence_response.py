"""Generated from Smithy shape ``com.amazonaws.location#BatchPutGeofenceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.batch_put_geofence_error_list
    import capo_location.types.batch_put_geofence_success_list


class BatchPutGeofenceResponse(TypedDict, closed=True):
    successes: "capo_location.types.batch_put_geofence_success_list.BatchPutGeofenceSuccessList"
    """<p>Contains each geofence that was successfully stored in a geofence collection.</p>"""
    errors: (
        "capo_location.types.batch_put_geofence_error_list.BatchPutGeofenceErrorList"
    )
    """<p>Contains additional error details for each geofence that failed to be stored in a geofence collection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchPutGeofenceResponse:
    out: BatchPutGeofenceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Successes") is not None:
        import capo_location.types.batch_put_geofence_success_list

        out["successes"] = (
            capo_location.types.batch_put_geofence_success_list._deserialize_json(
                data["Successes"]
            )
        )
    else:
        out["successes"] = []
    if data.get("Errors") is not None:
        import capo_location.types.batch_put_geofence_error_list

        out["errors"] = (
            capo_location.types.batch_put_geofence_error_list._deserialize_json(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


def _redact_sensitive(value: BatchPutGeofenceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "successes" in value:
        import capo_location.types.batch_put_geofence_success_list

        out["successes"] = (
            capo_location.types.batch_put_geofence_success_list._redact_sensitive(
                value["successes"]
            )
        )
    return out
