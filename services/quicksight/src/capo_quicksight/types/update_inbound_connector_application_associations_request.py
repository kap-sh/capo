"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateInboundConnectorApplicationAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.inbound_connector_association_arn_list
    import capo_quicksight.types.short_restrictive_resource_id


class UpdateInboundConnectorApplicationAssociationsRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    inbound_connector_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the inbound connector.</p>"""
    associate_access_control_applications: NotRequired[
        "capo_quicksight.types.inbound_connector_association_arn_list.InboundConnectorAssociationArnList"
    ]
    """<p>The ARNs of up to 20 access control applications to associate with the inbound connector. ARNs that are already associated are ignored.</p>"""
    disassociate_access_control_applications: NotRequired[
        "capo_quicksight.types.inbound_connector_association_arn_list.InboundConnectorAssociationArnList"
    ]
    """<p>The ARNs of up to 20 access control applications to disassociate from the inbound connector. ARNs that aren't associated are ignored.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateInboundConnectorApplicationAssociationsRequest) -> dict:
    out: dict = {}
    if "associate_access_control_applications" in value:
        import capo_quicksight.types.inbound_connector_association_arn_list

        out["AssociateAccessControlApplications"] = (
            capo_quicksight.types.inbound_connector_association_arn_list.serialize_json(
                value["associate_access_control_applications"]
            )
        )
    if "disassociate_access_control_applications" in value:
        import capo_quicksight.types.inbound_connector_association_arn_list

        out["DisassociateAccessControlApplications"] = (
            capo_quicksight.types.inbound_connector_association_arn_list.serialize_json(
                value["disassociate_access_control_applications"]
            )
        )
    return out


def deserialize_json(
    data: dict,
) -> UpdateInboundConnectorApplicationAssociationsRequest:
    out: UpdateInboundConnectorApplicationAssociationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("InboundConnectorId") is not None:
        out["inbound_connector_id"] = data["InboundConnectorId"]
    else:
        out["inbound_connector_id"] = ""
    if data.get("AssociateAccessControlApplications") is not None:
        import capo_quicksight.types.inbound_connector_association_arn_list

        out["associate_access_control_applications"] = (
            capo_quicksight.types.inbound_connector_association_arn_list.deserialize_json(
                data["AssociateAccessControlApplications"]
            )
        )
    if data.get("DisassociateAccessControlApplications") is not None:
        import capo_quicksight.types.inbound_connector_association_arn_list

        out["disassociate_access_control_applications"] = (
            capo_quicksight.types.inbound_connector_association_arn_list.deserialize_json(
                data["DisassociateAccessControlApplications"]
            )
        )
    return out
