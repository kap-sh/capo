"""Generated from Smithy shape ``com.amazonaws.coda#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.arn
    import capo_coda.types.client_token
    import capo_coda.types.tag_key_list


class UntagResourceInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    resource_arn: "capo_coda.types.arn.Arn"
    """<p>The ARN of the resource to untag.</p>"""
    tag_keys: "capo_coda.types.tag_key_list.TagKeyList"
    """<p>The keys of the tags to remove from the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["ResourceArn"] = value["resource_arn"]
    import capo_coda.types.tag_key_list

    out["TagKeys"] = capo_coda.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out
