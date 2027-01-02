"""Generated from Smithy shape ``com.amazonaws.appstream#AssociateApplicationFleetResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.application_fleet_association


class AssociateApplicationFleetResult(TypedDict, closed=True):
    application_fleet_association: NotRequired[
        "capo_appstream.types.application_fleet_association.ApplicationFleetAssociation"
    ]
    """<p>If fleet name is specified, this returns the list of applications that are associated to it. If application ARN is specified, this returns the list of fleets to which it is associated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateApplicationFleetResult:
    out: AssociateApplicationFleetResult = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationFleetAssociation") is not None:
        import capo_appstream.types.application_fleet_association

        out["application_fleet_association"] = (
            capo_appstream.types.application_fleet_association._deserialize_aws_json_1_1(
                data["ApplicationFleetAssociation"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociateApplicationFleetResult:
    out: AssociateApplicationFleetResult = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationFleetAssociation") is not None:
        import capo_appstream.types.application_fleet_association

        out["application_fleet_association"] = (
            capo_appstream.types.application_fleet_association._deserialize_cbor(
                data["ApplicationFleetAssociation"]
            )
        )
    return out
