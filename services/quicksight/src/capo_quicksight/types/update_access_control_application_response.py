"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateAccessControlApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.access_control_application_status
    import capo_quicksight.types.status_code2


class UpdateAccessControlApplicationResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    application_id: "str"
    """<p>The ID of the access control application.</p>"""
    arn: "str"
    """<p>The ARN of the access control application.</p>"""
    access_control_application_status: "capo_quicksight.types.access_control_application_status.AccessControlApplicationStatus"
    """<p>The status of the access control application.</p>"""
    last_updated_time: "datetime.datetime"
    """<p>The time when the access control application was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAccessControlApplicationResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    out["ApplicationId"] = value["application_id"]
    out["Arn"] = value["arn"]
    import capo_quicksight.types.access_control_application_status

    out["AccessControlApplicationStatus"] = (
        capo_quicksight.types.access_control_application_status.serialize_json(
            value["access_control_application_status"]
        )
    )
    import capo_quicksight.types._prelude.timestamp

    out["LastUpdatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["last_updated_time"]
    )
    return out


def deserialize_json(data: dict) -> UpdateAccessControlApplicationResponse:
    out: UpdateAccessControlApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("AccessControlApplicationStatus") is not None:
        import capo_quicksight.types.access_control_application_status

        out["access_control_application_status"] = (
            capo_quicksight.types.access_control_application_status.deserialize_json(
                data["AccessControlApplicationStatus"]
            )
        )
    else:
        import typing

        out["access_control_application_status"] = typing.cast(
            "capo_quicksight.types.access_control_application_status.AccessControlApplicationStatus",
            "",
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["last_updated_time"] = (
            capo_quicksight.types._prelude.timestamp.deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    else:
        import datetime

        out["last_updated_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
