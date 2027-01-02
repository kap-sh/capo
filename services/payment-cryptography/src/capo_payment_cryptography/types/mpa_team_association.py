"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#MpaTeamAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payment_cryptography.types.association_state
    import capo_payment_cryptography.types.mpa_operation
    import capo_payment_cryptography.types.mpa_status
    import capo_payment_cryptography.types.mpa_team_arn


class MpaTeamAssociation(TypedDict, closed=True):
    action: "capo_payment_cryptography.types.mpa_operation.MpaOperation"
    """<p>The protected operation associated with the MPA team.</p>"""
    mpa_team_arn: "capo_payment_cryptography.types.mpa_team_arn.MpaTeamArn"
    """<p>The ARN of the MPA team.</p>"""
    association_state: (
        "capo_payment_cryptography.types.association_state.AssociationState"
    )
    """<p>The state of the MPA team association.</p>"""
    mpa_status: NotRequired["capo_payment_cryptography.types.mpa_status.MpaStatus"]
    """<p>The MPA session status for the association, if applicable.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> MpaTeamAssociation:
    out: MpaTeamAssociation = {}  # type: ignore[typeddict-item]
    if data.get("Action") is not None:
        import capo_payment_cryptography.types.mpa_operation

        out["action"] = (
            capo_payment_cryptography.types.mpa_operation._deserialize_aws_json_1_0(
                data["Action"]
            )
        )
    else:
        import typing

        out["action"] = typing.cast(
            "capo_payment_cryptography.types.mpa_operation.MpaOperation", ""
        )
    if data.get("MpaTeamArn") is not None:
        out["mpa_team_arn"] = data["MpaTeamArn"]
    else:
        out["mpa_team_arn"] = ""
    if data.get("AssociationState") is not None:
        import capo_payment_cryptography.types.association_state

        out["association_state"] = (
            capo_payment_cryptography.types.association_state._deserialize_aws_json_1_0(
                data["AssociationState"]
            )
        )
    else:
        import typing

        out["association_state"] = typing.cast(
            "capo_payment_cryptography.types.association_state.AssociationState", ""
        )
    if data.get("MpaStatus") is not None:
        import capo_payment_cryptography.types.mpa_status

        out["mpa_status"] = (
            capo_payment_cryptography.types.mpa_status._deserialize_aws_json_1_0(
                data["MpaStatus"]
            )
        )
    return out
