"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleNumberExpression``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.rule_number_operator
    import capo_mailmanager.types.rule_number_to_evaluate


class RuleNumberExpression(TypedDict, closed=True):
    evaluate: "capo_mailmanager.types.rule_number_to_evaluate.RuleNumberToEvaluate"
    """<p>The number to evaluate in a numeric condition expression.</p>"""
    operator: "capo_mailmanager.types.rule_number_operator.RuleNumberOperator"
    """<p>The operator for a numeric condition expression.</p>"""
    value: "float"
    """<p>The value to evaluate in a numeric condition expression.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleNumberExpression) -> dict:
    out: dict = {}
    import capo_mailmanager.types.rule_number_to_evaluate

    out["Evaluate"] = (
        capo_mailmanager.types.rule_number_to_evaluate._serialize_aws_json_1_0(
            value["evaluate"]
        )
    )
    import capo_mailmanager.types.rule_number_operator

    out["Operator"] = (
        capo_mailmanager.types.rule_number_operator._serialize_aws_json_1_0(
            value["operator"]
        )
    )
    out["Value"] = (
        "NaN"
        if value["value"] != value["value"]
        else "Infinity"
        if value["value"] == float("inf")
        else "-Infinity"
        if value["value"] == float("-inf")
        else value["value"]
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> RuleNumberExpression:
    out: RuleNumberExpression = {}  # type: ignore[typeddict-item]
    if data.get("Evaluate") is not None:
        import capo_mailmanager.types.rule_number_to_evaluate

        out["evaluate"] = (
            capo_mailmanager.types.rule_number_to_evaluate._deserialize_aws_json_1_0(
                data["Evaluate"]
            )
        )
    else:
        out["evaluate"] = {"$unknown": {"name": ""}}
    if data.get("Operator") is not None:
        import capo_mailmanager.types.rule_number_operator

        out["operator"] = (
            capo_mailmanager.types.rule_number_operator._deserialize_aws_json_1_0(
                data["Operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_mailmanager.types.rule_number_operator.RuleNumberOperator", ""
        )
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    else:
        out["value"] = 0.0
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleNumberExpression) -> dict:
    out: dict = {}
    import capo_mailmanager.types.rule_number_to_evaluate

    out["Evaluate"] = capo_mailmanager.types.rule_number_to_evaluate._serialize_cbor(
        value["evaluate"]
    )
    import capo_mailmanager.types.rule_number_operator

    out["Operator"] = capo_mailmanager.types.rule_number_operator._serialize_cbor(
        value["operator"]
    )
    out["Value"] = value["value"]
    return out


def _deserialize_cbor(data: dict) -> RuleNumberExpression:
    out: RuleNumberExpression = {}  # type: ignore[typeddict-item]
    if data.get("Evaluate") is not None:
        import capo_mailmanager.types.rule_number_to_evaluate

        out["evaluate"] = (
            capo_mailmanager.types.rule_number_to_evaluate._deserialize_cbor(
                data["Evaluate"]
            )
        )
    else:
        out["evaluate"] = {"$unknown": {"name": ""}}
    if data.get("Operator") is not None:
        import capo_mailmanager.types.rule_number_operator

        out["operator"] = capo_mailmanager.types.rule_number_operator._deserialize_cbor(
            data["Operator"]
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_mailmanager.types.rule_number_operator.RuleNumberOperator", ""
        )
    if data.get("Value") is not None:
        out["value"] = float(data["Value"])
    else:
        out["value"] = 0.0
    return out
