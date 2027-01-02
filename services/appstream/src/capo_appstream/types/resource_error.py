"""Generated from Smithy shape ``com.amazonaws.appstream#ResourceError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.fleet_error_code
    import capo_appstream.types.string
    import capo_appstream.types.timestamp


class ResourceError(TypedDict, closed=True):
    error_code: NotRequired["capo_appstream.types.fleet_error_code.FleetErrorCode"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_appstream.types.string.String"]
    """<p>The error message.</p>"""
    error_timestamp: NotRequired["capo_appstream.types.timestamp.Timestamp"]
    """<p>The time the error occurred.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceError:
    out: ResourceError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        import capo_appstream.types.fleet_error_code

        out["error_code"] = (
            capo_appstream.types.fleet_error_code._deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ErrorTimestamp") is not None:
        import capo_appstream.types.timestamp

        out["error_timestamp"] = (
            capo_appstream.types.timestamp._deserialize_aws_json_1_1(
                data["ErrorTimestamp"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceError:
    out: ResourceError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        import capo_appstream.types.fleet_error_code

        out["error_code"] = capo_appstream.types.fleet_error_code._deserialize_cbor(
            data["ErrorCode"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    if data.get("ErrorTimestamp") is not None:
        import capo_appstream.types.timestamp

        out["error_timestamp"] = capo_appstream.types.timestamp._deserialize_cbor(
            data["ErrorTimestamp"]
        )
    return out
