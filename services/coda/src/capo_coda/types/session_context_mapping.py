"""Generated from Smithy shape ``com.amazonaws.coda#SessionContextMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.session_context_value_expression


class SessionContextMapping(TypedDict, closed=True):
    operator_entity: (
        "capo_coda.types.session_context_value_expression.SessionContextValueExpression"
    )
    """<p>The value expression for the operator entity, which sets <code>aws:CodaOperatorEntity</code>.</p>"""
    operator_department: NotRequired[
        "capo_coda.types.session_context_value_expression.SessionContextValueExpression"
    ]
    """<p>The value expression for the operator department, which sets <code>aws:CodaOperatorDepartment</code>.</p>"""
    operator_team: NotRequired[
        "capo_coda.types.session_context_value_expression.SessionContextValueExpression"
    ]
    """<p>The value expression for the operator team, which sets <code>aws:CodaOperatorTeam</code>.</p>"""
    operator: (
        "capo_coda.types.session_context_value_expression.SessionContextValueExpression"
    )
    """<p>The value expression for the operator, which sets <code>aws:CodaOperator</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SessionContextMapping) -> dict:
    out: dict = {}
    out["OperatorEntity"] = value["operator_entity"]
    if "operator_department" in value:
        out["OperatorDepartment"] = value["operator_department"]
    if "operator_team" in value:
        out["OperatorTeam"] = value["operator_team"]
    out["Operator"] = value["operator"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> SessionContextMapping:
    out: SessionContextMapping = {}  # type: ignore[typeddict-item]
    if data.get("OperatorEntity") is not None:
        out["operator_entity"] = data["OperatorEntity"]
    else:
        out["operator_entity"] = ""
    if data.get("OperatorDepartment") is not None:
        out["operator_department"] = data["OperatorDepartment"]
    if data.get("OperatorTeam") is not None:
        out["operator_team"] = data["OperatorTeam"]
    if data.get("Operator") is not None:
        out["operator"] = data["Operator"]
    else:
        out["operator"] = ""
    return out
