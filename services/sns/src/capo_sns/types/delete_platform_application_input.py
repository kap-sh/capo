"""Generated from Smithy shape ``com.amazonaws.sns#DeletePlatformApplicationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sns.types.string


class DeletePlatformApplicationInput(TypedDict, closed=True):
    platform_application_arn: "capo_sns.types.string.String"
    """<p> <code>PlatformApplicationArn</code> of platform application object to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeletePlatformApplicationInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}PlatformApplicationArn", str(value["platform_application_arn"]))
    )
