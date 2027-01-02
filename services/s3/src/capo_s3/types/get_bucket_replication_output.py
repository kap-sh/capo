"""Generated from Smithy shape ``com.amazonaws.s3#GetBucketReplicationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3.types.replication_configuration


class GetBucketReplicationOutput(TypedDict, closed=True):
    replication_configuration: NotRequired[
        "capo_s3.types.replication_configuration.ReplicationConfiguration"
    ]


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketReplicationOutput:
    out: GetBucketReplicationOutput = {}  # type: ignore[typeddict-item]
    child_replication_configuration = el.find("ReplicationConfiguration")
    if child_replication_configuration is not None:
        import capo_s3.types.replication_configuration

        out["replication_configuration"] = (
            capo_s3.types.replication_configuration._deserialize_xml(
                child_replication_configuration
            )
        )
    return out
