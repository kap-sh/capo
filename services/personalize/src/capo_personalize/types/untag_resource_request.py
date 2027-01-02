"""Generated from Smithy shape ``com.amazonaws.personalize#UntagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_personalize.types.arn.Arn"
    """<p>The resource's Amazon Resource Name (ARN).</p>"""
    tag_keys: "capo_personalize.types.tag_keys.TagKeys"
    """<p>The keys of the tags to be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_personalize.types.tag_keys

    out["tagKeys"] = capo_personalize.types.tag_keys._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


def _redact_sensitive(value: UntagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tag_keys" in value:
        import capo_personalize.types.tag_keys

        out["tag_keys"] = capo_personalize.types.tag_keys._redact_sensitive(
            value["tag_keys"]
        )
    return out
