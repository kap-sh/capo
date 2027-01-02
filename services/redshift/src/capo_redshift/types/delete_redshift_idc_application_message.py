"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteRedshiftIdcApplicationMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteRedshiftIdcApplicationMessage(TypedDict, closed=True):
    redshift_idc_application_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The ARN for a deleted Amazon Redshift IAM Identity Center application.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteRedshiftIdcApplicationMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "redshift_idc_application_arn" in value:
        pairs.append(
            (
                f"{key_prefix}RedshiftIdcApplicationArn",
                str(value["redshift_idc_application_arn"]),
            )
        )
