"""Generated from Smithy shape ``com.amazonaws.connect#DescribeInstanceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance
    import capo_connect.types.replication_configuration


class DescribeInstanceResponse(TypedDict, closed=True):
    instance: NotRequired["capo_connect.types.instance.Instance"]
    """<p>The name of the instance.</p>"""
    replication_configuration: NotRequired[
        "capo_connect.types.replication_configuration.ReplicationConfiguration"
    ]
    """<p>Status information about the replication process. This field is included only when you are using the <a href="https://docs.aws.amazon.com/connect/latest/APIReference/API_ReplicateInstance.html">ReplicateInstance</a> API to replicate a Connect Customer instance across Amazon Web Services Regions. For information about replicating Connect Customer instances, see <a href="https://docs.aws.amazon.com/connect/latest/adminguide/create-replica-connect-instance.html">Create a replica of your existing Connect Customer instance</a> in the <i>Connect Customer Administrator Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeInstanceResponse:
    out: DescribeInstanceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Instance") is not None:
        import capo_connect.types.instance

        out["instance"] = capo_connect.types.instance._deserialize_json(
            data["Instance"]
        )
    if data.get("ReplicationConfiguration") is not None:
        import capo_connect.types.replication_configuration

        out["replication_configuration"] = (
            capo_connect.types.replication_configuration._deserialize_json(
                data["ReplicationConfiguration"]
            )
        )
    return out


def _redact_sensitive(value: DescribeInstanceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "instance" in value:
        import capo_connect.types.instance

        out["instance"] = capo_connect.types.instance._redact_sensitive(
            value["instance"]
        )
    return out
