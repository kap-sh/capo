"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeKeyRegistrationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.key_registration
    import capo_quicksight.types.non_empty_string
    import capo_quicksight.types.q_data_key
    import capo_quicksight.types.status_code


class DescribeKeyRegistrationResponse(TypedDict, closed=True):
    aws_account_id: NotRequired["capo_quicksight.types.aws_account_id.AwsAccountId"]
    """<p>The ID of the Amazon Web Services account that contains the customer managed key registration specified in the request.</p>"""
    key_registration: NotRequired[
        "capo_quicksight.types.key_registration.KeyRegistration"
    ]
    """<p>A list of <code>RegisteredCustomerManagedKey</code> objects in a Quick Sight account.</p>"""
    q_data_key: NotRequired["capo_quicksight.types.q_data_key.QDataKey"]
    """<p>A list of <code>QDataKey</code> objects in a Quick Sight account.</p>"""
    request_id: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeKeyRegistrationResponse:
    out: DescribeKeyRegistrationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    if data.get("KeyRegistration") is not None:
        import capo_quicksight.types.key_registration

        out["key_registration"] = (
            capo_quicksight.types.key_registration._deserialize_json(
                data["KeyRegistration"]
            )
        )
    if data.get("QDataKey") is not None:
        import capo_quicksight.types.q_data_key

        out["q_data_key"] = capo_quicksight.types.q_data_key._deserialize_json(
            data["QDataKey"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = 0
    return out
