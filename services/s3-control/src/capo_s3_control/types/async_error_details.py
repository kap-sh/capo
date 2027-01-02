"""Generated from Smithy shape ``com.amazonaws.s3control#AsyncErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.max_length1024_string


class AsyncErrorDetails(TypedDict, closed=True):
    code: NotRequired["capo_s3_control.types.max_length1024_string.MaxLength1024String"]
    """<p>A string that uniquely identifies the error condition.</p>"""
    message: NotRequired[
        "capo_s3_control.types.max_length1024_string.MaxLength1024String"
    ]
    """<p>A generic description of the error condition in English.</p>"""
    resource: NotRequired[
        "capo_s3_control.types.max_length1024_string.MaxLength1024String"
    ]
    """<p>The identifier of the resource associated with the error.</p>"""
    request_id: NotRequired[
        "capo_s3_control.types.max_length1024_string.MaxLength1024String"
    ]
    """<p>The ID of the request associated with the error.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> AsyncErrorDetails:
    out: AsyncErrorDetails = {}  # type: ignore[typeddict-item]
    child_code = el.find("Code")
    if child_code is not None:
        out["code"] = str(child_code.text or "")
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    child_resource = el.find("Resource")
    if child_resource is not None:
        out["resource"] = str(child_resource.text or "")
    child_request_id = el.find("RequestId")
    if child_request_id is not None:
        out["request_id"] = str(child_request_id.text or "")
    return out
