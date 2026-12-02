"""Generated from Smithy shape ``com.amazonaws.budgets#SpendPrincipal``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.spend_principal_input_id
    import capo_budgets.types.spend_principal_type


class SpendPrincipal(TypedDict, closed=True):
    type: "capo_budgets.types.spend_principal_type.SpendPrincipalType"
    """<p>The kind of principal. Valid values are <code>IDENTITY_CENTER_USER</code> and <code>IAM_PRINCIPAL</code>.</p>"""
    id: "capo_budgets.types.spend_principal_input_id.SpendPrincipalInputId"
    """<p>The ID of the principal. The value depends on the principal type:</p> <ul> <li> <p>For an Identity Center user, specify the user ID.</p> </li> <li> <p>For an IAM principal, specify the ARN of the IAM root user, IAM user or role, or the STS assumed-role or federated-user ARN.</p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SpendPrincipal) -> dict:
    out: dict = {}
    import capo_budgets.types.spend_principal_type

    out["Type"] = capo_budgets.types.spend_principal_type.serialize_aws_json_1_1(
        value["type"]
    )
    out["Id"] = value["id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SpendPrincipal:
    out: SpendPrincipal = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_budgets.types.spend_principal_type

        out["type"] = capo_budgets.types.spend_principal_type.deserialize_aws_json_1_1(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_budgets.types.spend_principal_type.SpendPrincipalType", ""
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    return out


def redact_sensitive(value: SpendPrincipal) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "id" in value:
        out["id"] = "*** Sensitive Data Redacted ***"
    return out
