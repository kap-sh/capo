"""Generated from Smithy shape ``com.amazonaws.redshift#DeregisterNamespaceInputMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.consumer_identifier_list
    import capo_redshift.types.namespace_identifier_union


class DeregisterNamespaceInputMessage(TypedDict, closed=True):
    namespace_identifier: NotRequired[
        "capo_redshift.types.namespace_identifier_union.NamespaceIdentifierUnion"
    ]
    """<p>The unique identifier of the cluster or serverless namespace that you want to deregister.</p>"""
    consumer_identifiers: NotRequired[
        "capo_redshift.types.consumer_identifier_list.ConsumerIdentifierList"
    ]
    """<p>An array containing the ID of the consumer account that you want to deregister the cluster or serverless namespace from.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeregisterNamespaceInputMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "namespace_identifier" in value:
        import capo_redshift.types.namespace_identifier_union

        capo_redshift.types.namespace_identifier_union._serialize_query(
            value["namespace_identifier"], pairs, f"{key_prefix}NamespaceIdentifier"
        )
    if "consumer_identifiers" in value:
        import capo_redshift.types.consumer_identifier_list

        capo_redshift.types.consumer_identifier_list._serialize_query(
            value["consumer_identifiers"], pairs, f"{key_prefix}ConsumerIdentifiers"
        )
