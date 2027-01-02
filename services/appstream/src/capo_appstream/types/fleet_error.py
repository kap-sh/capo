"""Generated from Smithy shape ``com.amazonaws.appstream#FleetError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.fleet_error_code
    import capo_appstream.types.string


class FleetError(TypedDict, closed=True):
    error_code: NotRequired["capo_appstream.types.fleet_error_code.FleetErrorCode"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_appstream.types.string.String"]
    """<p>The error message.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FleetError:
    out: FleetError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        import capo_appstream.types.fleet_error_code

        out["error_code"] = (
            capo_appstream.types.fleet_error_code._deserialize_aws_json_1_1(
                data["ErrorCode"]
            )
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> FleetError:
    out: FleetError = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        import capo_appstream.types.fleet_error_code

        out["error_code"] = capo_appstream.types.fleet_error_code._deserialize_cbor(
            data["ErrorCode"]
        )
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
