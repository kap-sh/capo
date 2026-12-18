"""Generated from Smithy shape ``com.amazonaws.datazone#DisassociateEnvironmentRoleInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_id


class DisassociateEnvironmentRoleInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain in which an environment role is disassociated.</p>"""
    environment_identifier: "capo_datazone.types.environment_id.EnvironmentId"
    """<p>The ID of the environment.</p>"""
    environment_role_arn: "str"
    """<p>The ARN of the environment role.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DisassociateEnvironmentRoleInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DisassociateEnvironmentRoleInput:
    out: DisassociateEnvironmentRoleInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("environmentIdentifier") is not None:
        out["environment_identifier"] = data["environmentIdentifier"]
    else:
        out["environment_identifier"] = ""
    if data.get("environmentRoleArn") is not None:
        out["environment_role_arn"] = data["environmentRoleArn"]
    else:
        out["environment_role_arn"] = ""
    return out
