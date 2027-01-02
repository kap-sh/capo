"""Generated from Smithy shape ``com.amazonaws.redshift#DisassociateDataShareConsumerMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean_optional
    import capo_redshift.types.string


class DisassociateDataShareConsumerMessage(TypedDict, closed=True):
    data_share_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the datashare to remove association for.</p>"""
    disassociate_entire_account: NotRequired[
        "capo_redshift.types.boolean_optional.BooleanOptional"
    ]
    """<p>A value that specifies whether association for the datashare is removed from the entire account.</p>"""
    consumer_arn: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the consumer namespace that association for the datashare is removed from.</p>"""
    consumer_region: NotRequired["capo_redshift.types.string.String"]
    """<p>From a datashare consumer account, removes association of a datashare from all the existing and future namespaces in the specified Amazon Web Services Region.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisassociateDataShareConsumerMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "data_share_arn" in value:
        pairs.append((f"{key_prefix}DataShareArn", str(value["data_share_arn"])))
    if "disassociate_entire_account" in value:
        pairs.append(
            (
                f"{key_prefix}DisassociateEntireAccount",
                "true" if value["disassociate_entire_account"] else "false",
            )
        )
    if "consumer_arn" in value:
        pairs.append((f"{key_prefix}ConsumerArn", str(value["consumer_arn"])))
    if "consumer_region" in value:
        pairs.append((f"{key_prefix}ConsumerRegion", str(value["consumer_region"])))
