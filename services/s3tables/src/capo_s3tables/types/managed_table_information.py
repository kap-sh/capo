"""Generated from Smithy shape ``com.amazonaws.s3tables#ManagedTableInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.replication_information


class ManagedTableInformation(TypedDict, closed=True):
    replication_information: NotRequired[
        "capo_s3tables.types.replication_information.ReplicationInformation"
    ]
    """<p>If this table is a replica, contains information about the source table from which it is replicated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ManagedTableInformation:
    out: ManagedTableInformation = {}  # type: ignore[typeddict-item]
    if data.get("replicationInformation") is not None:
        import capo_s3tables.types.replication_information

        out["replication_information"] = (
            capo_s3tables.types.replication_information._deserialize_json(
                data["replicationInformation"]
            )
        )
    return out
