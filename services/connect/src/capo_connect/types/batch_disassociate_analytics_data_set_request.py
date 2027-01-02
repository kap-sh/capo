"""Generated from Smithy shape ``com.amazonaws.connect#BatchDisassociateAnalyticsDataSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.aws_account_id
    import capo_connect.types.data_set_ids
    import capo_connect.types.instance_id


class BatchDisassociateAnalyticsDataSetRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    data_set_ids: "capo_connect.types.data_set_ids.DataSetIds"
    """<p>An array of associated dataset identifiers to remove.</p>"""
    target_account_id: NotRequired["capo_connect.types.aws_account_id.AWSAccountId"]
    """<p>The identifier of the target account. Use to disassociate a dataset from a different account than the one containing the Connect Customer instance. If not specified, by default this value is the Amazon Web Services account that has the Connect Customer instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDisassociateAnalyticsDataSetRequest) -> dict:
    out: dict = {}
    import capo_connect.types.data_set_ids

    out["DataSetIds"] = capo_connect.types.data_set_ids._serialize_json(
        value["data_set_ids"]
    )
    if "target_account_id" in value:
        out["TargetAccountId"] = value["target_account_id"]
    return out
