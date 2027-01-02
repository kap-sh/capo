"""Generated from Smithy shape ``com.amazonaws.redshift#DeauthorizeDataShareMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeauthorizeDataShareMessage(TypedDict, closed=True):
    data_share_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The namespace Amazon Resource Name (ARN) of the datashare to remove authorization from.</p>"""
    consumer_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the data consumer that is to have authorization removed from the datashare. This identifier is an Amazon Web Services account ID or a keyword, such as ADX.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeauthorizeDataShareMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_share_arn" in value:
        pairs.append((f"{key_prefix}DataShareArn", str(value["data_share_arn"])))
    if "consumer_identifier" in value:
        pairs.append(
            (f"{key_prefix}ConsumerIdentifier", str(value["consumer_identifier"]))
        )
