"""Generated from Smithy shape ``com.amazonaws.connect#DeleteIntegrationAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.integration_association_id


class DeleteIntegrationAssociationRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    integration_association_id: (
        "capo_connect.types.integration_association_id.IntegrationAssociationId"
    )
    """<p>The identifier for the integration association.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteIntegrationAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteIntegrationAssociationRequest:
    out: DeleteIntegrationAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    else:
        out["instance_id"] = ""
    if data.get("IntegrationAssociationId") is not None:
        out["integration_association_id"] = data["IntegrationAssociationId"]
    else:
        out["integration_association_id"] = ""
    return out
