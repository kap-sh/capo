"""Generated from Smithy shape ``com.amazonaws.redshift#AuthorizeDataShareMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.string


class AuthorizeDataShareMessage(TypedDict, closed=True):
    data_share_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the datashare namespace that producers are to authorize sharing for.</p>"""
    consumer_identifier: NotRequired["capo_redshift.types.string.String"]
    """<p>The identifier of the data consumer that is authorized to access the datashare. This identifier is an Amazon Web Services account ID or a keyword, such as ADX.</p>"""
    allow_writes: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p>If set to true, allows write operations for a datashare.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AuthorizeDataShareMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_share_arn" in value:
        pairs.append((f"{key_prefix}DataShareArn", str(value["data_share_arn"])))
    if "consumer_identifier" in value:
        pairs.append(
            (f"{key_prefix}ConsumerIdentifier", str(value["consumer_identifier"]))
        )
    if "allow_writes" in value:
        pairs.append(
            (f"{key_prefix}AllowWrites", "true" if value["allow_writes"] else "false")
        )
