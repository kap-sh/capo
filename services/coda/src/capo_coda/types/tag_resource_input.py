"""Generated from Smithy shape ``com.amazonaws.coda#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.arn
    import capo_coda.types.client_token
    import capo_coda.types.tag_map


class TagResourceInput(TypedDict, closed=True):
    client_token: NotRequired["capo_coda.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    resource_arn: "capo_coda.types.arn.Arn"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_coda.types.tag_map.TagMap"
    """<p>The tags to add. A resource can have up to 50 tags.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["ResourceArn"] = value["resource_arn"]
    import capo_coda.types.tag_map

    out["Tags"] = capo_coda.types.tag_map._serialize_aws_json_1_0(value["tags"])
    return out
