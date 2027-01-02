"""Generated from Smithy shape ``com.amazonaws.licensemanager#CreateGrantVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.allowed_operation_list
    import capo_license_manager.types.arn
    import capo_license_manager.types.client_token
    import capo_license_manager.types.grant_status
    import capo_license_manager.types.options
    import capo_license_manager.types.status_reason_message
    import capo_license_manager.types.string


class CreateGrantVersionRequest(TypedDict, closed=True):
    client_token: "capo_license_manager.types.client_token.ClientToken"
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    grant_arn: "capo_license_manager.types.arn.Arn"
    """<p>Amazon Resource Name (ARN) of the grant.</p>"""
    grant_name: NotRequired["capo_license_manager.types.string.String"]
    """<p>Grant name.</p>"""
    allowed_operations: NotRequired[
        "capo_license_manager.types.allowed_operation_list.AllowedOperationList"
    ]
    """<p>Allowed operations for the grant.</p>"""
    status: NotRequired["capo_license_manager.types.grant_status.GrantStatus"]
    """<p>Grant status.</p>"""
    status_reason: NotRequired[
        "capo_license_manager.types.status_reason_message.StatusReasonMessage"
    ]
    """<p>Grant status reason.</p>"""
    source_version: NotRequired["capo_license_manager.types.string.String"]
    """<p>Current version of the grant.</p>"""
    options: NotRequired["capo_license_manager.types.options.Options"]
    """<p>The options specified for the grant.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateGrantVersionRequest) -> dict:
    out: dict = {}
    out["ClientToken"] = value["client_token"]
    out["GrantArn"] = value["grant_arn"]
    if "grant_name" in value:
        out["GrantName"] = value["grant_name"]
    if "allowed_operations" in value:
        import capo_license_manager.types.allowed_operation_list

        out["AllowedOperations"] = (
            capo_license_manager.types.allowed_operation_list._serialize_aws_json_1_1(
                value["allowed_operations"]
            )
        )
    if "status" in value:
        import capo_license_manager.types.grant_status

        out["Status"] = capo_license_manager.types.grant_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "status_reason" in value:
        out["StatusReason"] = value["status_reason"]
    if "source_version" in value:
        out["SourceVersion"] = value["source_version"]
    if "options" in value:
        import capo_license_manager.types.options

        out["Options"] = capo_license_manager.types.options._serialize_aws_json_1_1(
            value["options"]
        )
    return out
