"""Generated from Smithy shape ``com.amazonaws.forecast#UntagResourceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_forecast.types.arn
    import capo_forecast.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_forecast.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) that identifies the resource for which to list the tags. </p>"""
    tag_keys: "capo_forecast.types.tag_keys.TagKeys"
    """<p>The keys of the tags to be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_forecast.types.tag_keys

    out["TagKeys"] = capo_forecast.types.tag_keys._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


def _redact_sensitive(value: UntagResourceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tag_keys" in value:
        import capo_forecast.types.tag_keys

        out["tag_keys"] = capo_forecast.types.tag_keys._redact_sensitive(
            value["tag_keys"]
        )
    return out
