"""Generated from Smithy shape ``com.amazonaws.s3control#AsyncOperation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.async_creation_timestamp
    import capo_s3_control.types.async_operation_name
    import capo_s3_control.types.async_request_parameters
    import capo_s3_control.types.async_request_status
    import capo_s3_control.types.async_request_token_arn
    import capo_s3_control.types.async_response_details


class AsyncOperation(TypedDict, closed=True):
    creation_time: NotRequired[
        "capo_s3_control.types.async_creation_timestamp.AsyncCreationTimestamp"
    ]
    """<p>The time that the request was sent to the service.</p>"""
    operation: NotRequired[
        "capo_s3_control.types.async_operation_name.AsyncOperationName"
    ]
    """<p>The specific operation for the asynchronous request.</p>"""
    request_token_arn: NotRequired[
        "capo_s3_control.types.async_request_token_arn.AsyncRequestTokenARN"
    ]
    """<p>The request token associated with the request.</p>"""
    request_parameters: NotRequired[
        "capo_s3_control.types.async_request_parameters.AsyncRequestParameters"
    ]
    """<p>The parameters associated with the request.</p>"""
    request_status: NotRequired[
        "capo_s3_control.types.async_request_status.AsyncRequestStatus"
    ]
    """<p>The current status of the request.</p>"""
    response_details: NotRequired[
        "capo_s3_control.types.async_response_details.AsyncResponseDetails"
    ]
    """<p>The details of the response.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AsyncOperation:
    out: AsyncOperation = {}  # type: ignore[typeddict-item]
    child_creation_time = el.find("CreationTime")
    if child_creation_time is not None:
        import capo_s3_control.types.async_creation_timestamp

        out["creation_time"] = (
            capo_s3_control.types.async_creation_timestamp._deserialize_xml(
                child_creation_time
            )
        )
    child_operation = el.find("Operation")
    if child_operation is not None:
        import capo_s3_control.types.async_operation_name

        out["operation"] = capo_s3_control.types.async_operation_name._deserialize_xml(
            child_operation
        )
    child_request_token_arn = el.find("RequestTokenARN")
    if child_request_token_arn is not None:
        out["request_token_arn"] = str(child_request_token_arn.text or "")
    child_request_parameters = el.find("RequestParameters")
    if child_request_parameters is not None:
        import capo_s3_control.types.async_request_parameters

        out["request_parameters"] = (
            capo_s3_control.types.async_request_parameters._deserialize_xml(
                child_request_parameters
            )
        )
    child_request_status = el.find("RequestStatus")
    if child_request_status is not None:
        out["request_status"] = str(child_request_status.text or "")
    child_response_details = el.find("ResponseDetails")
    if child_response_details is not None:
        import capo_s3_control.types.async_response_details

        out["response_details"] = (
            capo_s3_control.types.async_response_details._deserialize_xml(
                child_response_details
            )
        )
    return out
