"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDataAssociationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.aws_account_id
    import capo_connect.types.data_set_id
    import capo_connect.types.string


class AnalyticsDataAssociationResult(TypedDict, closed=True):
    data_set_id: NotRequired["capo_connect.types.data_set_id.DataSetId"]
    """<p>The identifier of the dataset.</p>"""
    target_account_id: NotRequired["capo_connect.types.aws_account_id.AWSAccountId"]
    """<p>The identifier of the target account. </p>"""
    resource_share_id: NotRequired["capo_connect.types.string.String"]
    """<p>The Resource Access Manager share ID.</p>"""
    resource_share_arn: NotRequired["capo_connect.types.arn.ARN"]
    """<p>The Amazon Resource Name (ARN) of the Resource Access Manager share. </p>"""
    resource_share_status: NotRequired["capo_connect.types.string.String"]
    """<p>The Amazon Web Services Resource Access Manager status of association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyticsDataAssociationResult:
    out: AnalyticsDataAssociationResult = {}  # type: ignore[typeddict-item]
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    if data.get("TargetAccountId") is not None:
        out["target_account_id"] = data["TargetAccountId"]
    if data.get("ResourceShareId") is not None:
        out["resource_share_id"] = data["ResourceShareId"]
    if data.get("ResourceShareArn") is not None:
        out["resource_share_arn"] = data["ResourceShareArn"]
    if data.get("ResourceShareStatus") is not None:
        out["resource_share_status"] = data["ResourceShareStatus"]
    return out
