"""Generated from Smithy shape ``com.amazonaws.directconnect#DisassociateConnectionsFromResiliencyGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.resiliency_group_association_list


class DisassociateConnectionsFromResiliencyGroupResult(TypedDict, closed=True):
    resiliency_group_associations: NotRequired[
        "capo_direct_connect.types.resiliency_group_association_list.ResiliencyGroupAssociationList"
    ]
    """<p>The connection associations for the resiliency group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DisassociateConnectionsFromResiliencyGroupResult:
    out: DisassociateConnectionsFromResiliencyGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyGroupAssociations") is not None:
        import capo_direct_connect.types.resiliency_group_association_list

        out["resiliency_group_associations"] = (
            capo_direct_connect.types.resiliency_group_association_list._deserialize_aws_json_1_1(
                data["resiliencyGroupAssociations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateConnectionsFromResiliencyGroupResult:
    out: DisassociateConnectionsFromResiliencyGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyGroupAssociations") is not None:
        import capo_direct_connect.types.resiliency_group_association_list

        out["resiliency_group_associations"] = (
            capo_direct_connect.types.resiliency_group_association_list._deserialize_cbor(
                data["resiliencyGroupAssociations"]
            )
        )
    return out
