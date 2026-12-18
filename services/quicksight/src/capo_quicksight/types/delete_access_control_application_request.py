"""Generated from Smithy shape ``com.amazonaws.quicksight#DeleteAccessControlApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.short_restrictive_resource_id


class DeleteAccessControlApplicationRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    application_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the access control application to delete.</p>"""
    idc_application_arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of an IAM Identity Center application that Quick Sight created for an access control application that has already been deleted. Provide this ARN to clean up the IAM Identity Center application.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteAccessControlApplicationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteAccessControlApplicationRequest:
    out: DeleteAccessControlApplicationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("IdcApplicationArn") is not None:
        out["idc_application_arn"] = data["IdcApplicationArn"]
    return out
