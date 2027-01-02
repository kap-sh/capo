"""Generated from Smithy shape ``com.amazonaws.lightsail#BucketCorsConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.bucket_cors_rules


class BucketCorsConfig(TypedDict, closed=True):
    rules: NotRequired["capo_lightsail.types.bucket_cors_rules.BucketCorsRules"]
    """<p>A set of origins and methods (cross-origin access that you want to allow). You can add up to 20 rules to the configuration. The total size is limited to 64 KB.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BucketCorsConfig) -> dict:
    out: dict = {}
    if "rules" in value:
        import capo_lightsail.types.bucket_cors_rules

        out["rules"] = capo_lightsail.types.bucket_cors_rules._serialize_aws_json_1_1(
            value["rules"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> BucketCorsConfig:
    out: BucketCorsConfig = {}  # type: ignore[typeddict-item]
    if data.get("rules") is not None:
        import capo_lightsail.types.bucket_cors_rules

        out["rules"] = capo_lightsail.types.bucket_cors_rules._deserialize_aws_json_1_1(
            data["rules"]
        )
    return out
