"""Generated from Smithy shape ``com.amazonaws.outposts#BlockingInstance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.account_id
    import capo_outposts.types.aws_service_name
    import capo_outposts.types.instance_id


class BlockingInstance(TypedDict, closed=True):
    instance_id: NotRequired["capo_outposts.types.instance_id.InstanceId"]
    """<p>The ID of the blocking instance.</p>"""
    account_id: NotRequired["capo_outposts.types.account_id.AccountId"]
    aws_service_name: NotRequired["capo_outposts.types.aws_service_name.AWSServiceName"]
    """<p>The Amazon Web Services service name that owns the specified blocking instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BlockingInstance:
    out: BlockingInstance = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("AwsServiceName") is not None:
        import capo_outposts.types.aws_service_name

        out["aws_service_name"] = (
            capo_outposts.types.aws_service_name._deserialize_json(
                data["AwsServiceName"]
            )
        )
    return out
