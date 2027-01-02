"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DeletePlatformVersionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.platform_arn


class DeletePlatformVersionRequest(TypedDict, closed=True):
    platform_arn: NotRequired["capo_elastic_beanstalk.types.platform_arn.PlatformArn"]
    """<p>The ARN of the version of the custom platform.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeletePlatformVersionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "platform_arn" in value:
        pairs.append((f"{key_prefix}PlatformArn", str(value["platform_arn"])))
