"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeAccessControlApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application
    import capo_quicksight.types.status_code2


class DescribeAccessControlApplicationResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    access_control_application: (
        "capo_quicksight.types.access_control_application.AccessControlApplication"
    )
    """<p>The access control application.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAccessControlApplicationResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    import capo_quicksight.types.access_control_application

    out["AccessControlApplication"] = (
        capo_quicksight.types.access_control_application.serialize_json(
            value["access_control_application"]
        )
    )
    return out


def deserialize_json(data: dict) -> DescribeAccessControlApplicationResponse:
    out: DescribeAccessControlApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("AccessControlApplication") is not None:
        import capo_quicksight.types.access_control_application

        out["access_control_application"] = (
            capo_quicksight.types.access_control_application.deserialize_json(
                data["AccessControlApplication"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeAccessControlApplicationResponse.access_control_application required"
        )
    return out
