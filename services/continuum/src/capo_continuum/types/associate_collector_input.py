"""Generated from Smithy shape ``com.amazonaws.continuum#AssociateCollectorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.association_client_token
    import capo_continuum.types.association_collector_arn
    import capo_continuum.types.environment_id
    import capo_continuum.types.environment_source_role_arn


class AssociateCollectorInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    client_token: NotRequired[
        "capo_continuum.types.association_client_token.AssociationClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    collector_arn: (
        "capo_continuum.types.association_collector_arn.AssociationCollectorArn"
    )
    """<p>The Amazon Resource Name (ARN) of the collector.</p>"""
    collector_data_access_role_arn: (
        "capo_continuum.types.environment_source_role_arn.EnvironmentSourceRoleArn"
    )
    """<p>The Amazon Resource Name (ARN) of the collector Data Access Role.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AssociateCollectorInput) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["collectorArn"] = value["collector_arn"]
    out["collectorDataAccessRoleArn"] = value["collector_data_access_role_arn"]
    return out


def deserialize_json(data: dict) -> AssociateCollectorInput:
    out: AssociateCollectorInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    else:
        out["environment_id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("collectorArn") is not None:
        out["collector_arn"] = data["collectorArn"]
    else:
        out["collector_arn"] = ""
    if data.get("collectorDataAccessRoleArn") is not None:
        out["collector_data_access_role_arn"] = data["collectorDataAccessRoleArn"]
    else:
        out["collector_data_access_role_arn"] = ""
    return out
