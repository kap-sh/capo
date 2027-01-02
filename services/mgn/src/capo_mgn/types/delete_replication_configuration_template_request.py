"""Generated from Smithy shape ``com.amazonaws.mgn#DeleteReplicationConfigurationTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.replication_configuration_template_id


class DeleteReplicationConfigurationTemplateRequest(TypedDict, closed=True):
    replication_configuration_template_id: "capo_mgn.types.replication_configuration_template_id.ReplicationConfigurationTemplateID"
    """<p>Request to delete Replication Configuration Template from service by Replication Configuration Template ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteReplicationConfigurationTemplateRequest) -> dict:
    out: dict = {}
    out["replicationConfigurationTemplateID"] = value[
        "replication_configuration_template_id"
    ]
    return out
