"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateAccessControlApplicationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.access_control_application_status
    import capo_quicksight.types.quick_authentication_config_create_output
    import capo_quicksight.types.status_code2


class CreateAccessControlApplicationResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    application_id: "str"
    """<p>The ID of the access control application.</p>"""
    arn: "str"
    """<p>The ARN of the access control application.</p>"""
    access_control_application_status: "capo_quicksight.types.access_control_application_status.AccessControlApplicationStatus"
    """<p>The status of the access control application. A new application is always <code>ENABLED</code>.</p>"""
    created_time: "datetime.datetime"
    """<p>The time when the access control application was created.</p>"""
    tenant_url: "str"
    """<p>The tenant URL of the access control application.</p>"""
    idc_application_arn: NotRequired["str"]
    """<p>The ARN of the Amazon Web Services IAM Identity Center application that Quick Sight manages for this access control application. This value is present when the <code>IdpAuthorizingType</code> is <code>IDC_AUTH_CODE</code>, or when a trusted token issuer is configured.</p>"""
    quick_authentication_configuration: NotRequired[
        "capo_quicksight.types.quick_authentication_config_create_output.QuickAuthenticationConfigCreateOutput"
    ]
    """<p>The generated Quick Sight authentication configuration. It contains the generated client ID.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateAccessControlApplicationResponse) -> dict:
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

    out["CreatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_time"]
    )
    out["TenantUrl"] = value["tenant_url"]
    if "idc_application_arn" in value:
        out["IdcApplicationArn"] = value["idc_application_arn"]
    if "quick_authentication_configuration" in value:
        import capo_quicksight.types.quick_authentication_config_create_output

        out["QuickAuthenticationConfiguration"] = (
            capo_quicksight.types.quick_authentication_config_create_output.serialize_json(
                value["quick_authentication_configuration"]
            )
        )
    return out


def deserialize_json(data: dict) -> CreateAccessControlApplicationResponse:
    out: CreateAccessControlApplicationResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_time"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    else:
        import datetime

        out["created_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("TenantUrl") is not None:
        out["tenant_url"] = data["TenantUrl"]
    else:
        out["tenant_url"] = ""
    if data.get("IdcApplicationArn") is not None:
        out["idc_application_arn"] = data["IdcApplicationArn"]
    if data.get("QuickAuthenticationConfiguration") is not None:
        import capo_quicksight.types.quick_authentication_config_create_output

        out["quick_authentication_configuration"] = (
            capo_quicksight.types.quick_authentication_config_create_output.deserialize_json(
                data["QuickAuthenticationConfiguration"]
            )
        )
    return out
