"""Generated from Smithy shape ``com.amazonaws.redshift#AssociateDataShareConsumerMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.string


class AssociateDataShareConsumerMessage(TypedDict, closed=True):
    data_share_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the datashare that the consumer is to use.</p>"""
    associate_entire_account: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>A value that specifies whether the datashare is associated with the entire account.</p>"""
    consumer_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the consumer namespace associated with the datashare.</p>"""
    consumer_region: NotRequired["capo_redshift.types.string.String"]
    """<p>From a datashare consumer account, associates a datashare with all existing and future namespaces in the specified Amazon Web Services Region.</p>"""
    allow_writes: NotRequired["capo_redshift.types.boolean_optional.BooleanOptional"]
    """<p>If set to true, allows write operations for a datashare.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AssociateDataShareConsumerMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_share_arn" in value:
        pairs.append((f"{key_prefix}DataShareArn", str(value["data_share_arn"])))
    if "associate_entire_account" in value:
        pairs.append(
            (
                f"{key_prefix}AssociateEntireAccount",
                "true" if value["associate_entire_account"] else "false",
            )
        )
    if "consumer_arn" in value:
        pairs.append((f"{key_prefix}ConsumerArn", str(value["consumer_arn"])))
    if "consumer_region" in value:
        pairs.append((f"{key_prefix}ConsumerRegion", str(value["consumer_region"])))
    if "allow_writes" in value:
        pairs.append(
            (f"{key_prefix}AllowWrites", "true" if value["allow_writes"] else "false")
        )
