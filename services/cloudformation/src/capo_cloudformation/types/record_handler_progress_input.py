"""Generated from Smithy shape ``com.amazonaws.cloudformation#RecordHandlerProgressInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.client_request_token
    import capo_cloudformation.types.client_token
    import capo_cloudformation.types.handler_error_code
    import capo_cloudformation.types.operation_status
    import capo_cloudformation.types.resource_model
    import capo_cloudformation.types.status_message


class RecordHandlerProgressInput(TypedDict, closed=True):
    bearer_token: NotRequired["capo_cloudformation.types.client_token.ClientToken"]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""
    operation_status: NotRequired[
        "capo_cloudformation.types.operation_status.OperationStatus"
    ]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""
    current_operation_status: NotRequired[
        "capo_cloudformation.types.operation_status.OperationStatus"
    ]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""
    status_message: NotRequired[
        "capo_cloudformation.types.status_message.StatusMessage"
    ]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""
    error_code: NotRequired[
        "capo_cloudformation.types.handler_error_code.HandlerErrorCode"
    ]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""
    resource_model: NotRequired[
        "capo_cloudformation.types.resource_model.ResourceModel"
    ]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""
    client_request_token: NotRequired[
        "capo_cloudformation.types.client_request_token.ClientRequestToken"
    ]
    """<p>Reserved for use by the <a href="https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/what-is-cloudformation-cli.html">CloudFormation CLI</a>.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RecordHandlerProgressInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "bearer_token" in value:
        pairs.append((f"{key_prefix}BearerToken", str(value["bearer_token"])))
    if "operation_status" in value:
        import capo_cloudformation.types.operation_status

        capo_cloudformation.types.operation_status._serialize_query(
            value["operation_status"], pairs, f"{key_prefix}OperationStatus"
        )
    if "current_operation_status" in value:
        import capo_cloudformation.types.operation_status

        capo_cloudformation.types.operation_status._serialize_query(
            value["current_operation_status"],
            pairs,
            f"{key_prefix}CurrentOperationStatus",
        )
    if "status_message" in value:
        pairs.append((f"{key_prefix}StatusMessage", str(value["status_message"])))
    if "error_code" in value:
        import capo_cloudformation.types.handler_error_code

        capo_cloudformation.types.handler_error_code._serialize_query(
            value["error_code"], pairs, f"{key_prefix}ErrorCode"
        )
    if "resource_model" in value:
        pairs.append((f"{key_prefix}ResourceModel", str(value["resource_model"])))
    if "client_request_token" in value:
        pairs.append(
            (f"{key_prefix}ClientRequestToken", str(value["client_request_token"]))
        )
