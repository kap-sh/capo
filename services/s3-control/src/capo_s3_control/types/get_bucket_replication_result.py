"""Generated from Smithy shape ``com.amazonaws.s3control#GetBucketReplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.replication_configuration


class GetBucketReplicationResult(TypedDict, closed=True):
    replication_configuration: NotRequired[
        "capo_s3_control.types.replication_configuration.ReplicationConfiguration"
    ]
    """<p>A container for one or more replication rules. A replication configuration must have at least one rule and you can add up to 100 rules. The maximum size of a replication configuration is 128 KB.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetBucketReplicationResult:
    out: GetBucketReplicationResult = {}  # type: ignore[typeddict-item]
    child_replication_configuration = el.find("ReplicationConfiguration")
    if child_replication_configuration is not None:
        import capo_s3_control.types.replication_configuration

        out["replication_configuration"] = (
            capo_s3_control.types.replication_configuration._deserialize_xml(
                child_replication_configuration
            )
        )
    return out
