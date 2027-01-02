"""Generated from Smithy shape ``com.amazonaws.personalize#TagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_personalize.types.arn.Arn"
    """<p>The resource's Amazon Resource Name (ARN).</p>"""
    tags: "capo_personalize.types.tags.Tags"
    """<p>Tags to apply to the resource. For more information see <a href="https://docs.aws.amazon.com/personalize/latest/dg/tagging-resources.html">Tagging Amazon Personalize resources</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_personalize.types.tags

    out["tags"] = capo_personalize.types.tags._serialize_aws_json_1_1(value["tags"])
    return out


def _redact_sensitive(value: TagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tags" in value:
        import capo_personalize.types.tags

        out["tags"] = capo_personalize.types.tags._redact_sensitive(value["tags"])
    return out
