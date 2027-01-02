"""Generated from Smithy shape ``com.amazonaws.macie2#ReplicationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__list_of__string


class ReplicationDetails(TypedDict, closed=True):
    replicated: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the bucket is configured to replicate one or more objects to any destination.</p>"""
    replicated_externally: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the bucket is configured to replicate one or more objects to a bucket for an Amazon Web Services account that isn't part of your Amazon Macie organization. An <i>Amazon Macie organization</i> is a set of Macie accounts that are centrally managed as a group of related accounts through Organizations or by Macie invitation.</p>"""
    replication_accounts: NotRequired[
        "capo_macie2.types.__list_of__string.__listOf__string"
    ]
    """<p>An array of Amazon Web Services account IDs, one for each Amazon Web Services account that owns a bucket that the bucket is configured to replicate one or more objects to.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReplicationDetails:
    out: ReplicationDetails = {}  # type: ignore[typeddict-item]
    if data.get("replicated") is not None:
        out["replicated"] = data["replicated"]
    if data.get("replicatedExternally") is not None:
        out["replicated_externally"] = data["replicatedExternally"]
    if data.get("replicationAccounts") is not None:
        import capo_macie2.types.__list_of__string

        out["replication_accounts"] = (
            capo_macie2.types.__list_of__string._deserialize_json(
                data["replicationAccounts"]
            )
        )
    return out
