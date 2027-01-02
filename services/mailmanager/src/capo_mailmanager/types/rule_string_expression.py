"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleStringExpression``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.rule_string_list
    import capo_mailmanager.types.rule_string_operator
    import capo_mailmanager.types.rule_string_to_evaluate


class RuleStringExpression(TypedDict, closed=True):
    evaluate: "capo_mailmanager.types.rule_string_to_evaluate.RuleStringToEvaluate"
    """<p>The string to evaluate in a string condition expression.</p>"""
    operator: "capo_mailmanager.types.rule_string_operator.RuleStringOperator"
    """<p>The matching operator for a string condition expression.</p>"""
    values: "capo_mailmanager.types.rule_string_list.RuleStringList"
    """<p>The string(s) to be evaluated in a string condition expression. For all operators, except for NOT_EQUALS, if multiple values are given, the values are processed as an OR. That is, if any of the values match the email's string using the given operator, the condition is deemed to match. However, for NOT_EQUALS, the condition is only deemed to match if none of the given strings match the email's string.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleStringExpression) -> dict:
    out: dict = {}
    import capo_mailmanager.types.rule_string_to_evaluate

    out["Evaluate"] = (
        capo_mailmanager.types.rule_string_to_evaluate._serialize_aws_json_1_0(
            value["evaluate"]
        )
    )
    import capo_mailmanager.types.rule_string_operator

    out["Operator"] = (
        capo_mailmanager.types.rule_string_operator._serialize_aws_json_1_0(
            value["operator"]
        )
    )
    import capo_mailmanager.types.rule_string_list

    out["Values"] = capo_mailmanager.types.rule_string_list._serialize_aws_json_1_0(
        value["values"]
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> RuleStringExpression:
    out: RuleStringExpression = {}  # type: ignore[typeddict-item]
    if data.get("Evaluate") is not None:
        import capo_mailmanager.types.rule_string_to_evaluate

        out["evaluate"] = (
            capo_mailmanager.types.rule_string_to_evaluate._deserialize_aws_json_1_0(
                data["Evaluate"]
            )
        )
    else:
        out["evaluate"] = {"$unknown": {"name": ""}}
    if data.get("Operator") is not None:
        import capo_mailmanager.types.rule_string_operator

        out["operator"] = (
            capo_mailmanager.types.rule_string_operator._deserialize_aws_json_1_0(
                data["Operator"]
            )
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_mailmanager.types.rule_string_operator.RuleStringOperator", ""
        )
    if data.get("Values") is not None:
        import capo_mailmanager.types.rule_string_list

        out["values"] = (
            capo_mailmanager.types.rule_string_list._deserialize_aws_json_1_0(
                data["Values"]
            )
        )
    else:
        out["values"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleStringExpression) -> dict:
    out: dict = {}
    import capo_mailmanager.types.rule_string_to_evaluate

    out["Evaluate"] = capo_mailmanager.types.rule_string_to_evaluate._serialize_cbor(
        value["evaluate"]
    )
    import capo_mailmanager.types.rule_string_operator

    out["Operator"] = capo_mailmanager.types.rule_string_operator._serialize_cbor(
        value["operator"]
    )
    import capo_mailmanager.types.rule_string_list

    out["Values"] = capo_mailmanager.types.rule_string_list._serialize_cbor(
        value["values"]
    )
    return out


def _deserialize_cbor(data: dict) -> RuleStringExpression:
    out: RuleStringExpression = {}  # type: ignore[typeddict-item]
    if data.get("Evaluate") is not None:
        import capo_mailmanager.types.rule_string_to_evaluate

        out["evaluate"] = (
            capo_mailmanager.types.rule_string_to_evaluate._deserialize_cbor(
                data["Evaluate"]
            )
        )
    else:
        out["evaluate"] = {"$unknown": {"name": ""}}
    if data.get("Operator") is not None:
        import capo_mailmanager.types.rule_string_operator

        out["operator"] = capo_mailmanager.types.rule_string_operator._deserialize_cbor(
            data["Operator"]
        )
    else:
        import typing

        out["operator"] = typing.cast(
            "capo_mailmanager.types.rule_string_operator.RuleStringOperator", ""
        )
    if data.get("Values") is not None:
        import capo_mailmanager.types.rule_string_list

        out["values"] = capo_mailmanager.types.rule_string_list._deserialize_cbor(
            data["Values"]
        )
    else:
        out["values"] = []
    return out


def _redact_sensitive(value: RuleStringExpression) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        import capo_mailmanager.types.rule_string_list

        out["values"] = capo_mailmanager.types.rule_string_list._redact_sensitive(
            value["values"]
        )
    return out
