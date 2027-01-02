"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateConnectionAliasResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.connection_identifier


class AssociateConnectionAliasResult(TypedDict, closed=True):
    connection_identifier: NotRequired[
        "capo_workspaces.types.connection_identifier.ConnectionIdentifier"
    ]
    """<p>The identifier of the connection alias association. You use the connection identifier in the DNS TXT record when you're configuring your DNS routing policies. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateConnectionAliasResult:
    out: AssociateConnectionAliasResult = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionIdentifier") is not None:
        out["connection_identifier"] = data["ConnectionIdentifier"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociateConnectionAliasResult:
    out: AssociateConnectionAliasResult = {}  # type: ignore[typeddict-item]
    if data.get("ConnectionIdentifier") is not None:
        out["connection_identifier"] = data["ConnectionIdentifier"]
    return out
