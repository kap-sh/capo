"""Generated from Smithy shape ``com.amazonaws.cloudformation#BatchDescribeTypeConfigurationsError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.error_code
    import capo_cloudformation.types.error_message
    import capo_cloudformation.types.type_configuration_identifier


class BatchDescribeTypeConfigurationsError(TypedDict, closed=True):
    error_code: NotRequired["capo_cloudformation.types.error_code.ErrorCode"]
    """<p>The error code.</p>"""
    error_message: NotRequired["capo_cloudformation.types.error_message.ErrorMessage"]
    """<p>The error message.</p>"""
    type_configuration_identifier: NotRequired[
        "capo_cloudformation.types.type_configuration_identifier.TypeConfigurationIdentifier"
    ]
    """<p>Identifying information for the configuration of a CloudFormation extension.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> BatchDescribeTypeConfigurationsError:
    out: BatchDescribeTypeConfigurationsError = {}  # type: ignore[typeddict-item]
    child_error_code = el.find("ErrorCode")
    if child_error_code is not None:
        out["error_code"] = str(child_error_code.text or "")
    child_error_message = el.find("ErrorMessage")
    if child_error_message is not None:
        out["error_message"] = str(child_error_message.text or "")
    child_type_configuration_identifier = el.find("TypeConfigurationIdentifier")
    if child_type_configuration_identifier is not None:
        import capo_cloudformation.types.type_configuration_identifier

        out["type_configuration_identifier"] = (
            capo_cloudformation.types.type_configuration_identifier._deserialize_query(
                child_type_configuration_identifier
            )
        )
    return out
