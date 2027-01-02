"""Generated from Smithy shape ``com.amazonaws.redshift#RejectDataShareMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class RejectDataShareMessage(TypedDict, closed=True):
    data_share_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the datashare to reject.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RejectDataShareMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_share_arn" in value:
        pairs.append((f"{key_prefix}DataShareArn", str(value["data_share_arn"])))
