"""Generated from Smithy shape ``com.amazonaws.budgets#IdentityCenterAttributeValues``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_budgets.types.identity_center_attribute_name
    import capo_budgets.types.identity_center_attribute_value_list
    import capo_budgets.types.match_options


class IdentityCenterAttributeValues(TypedDict, closed=True):
    key: "capo_budgets.types.identity_center_attribute_name.IdentityCenterAttributeName"
    """<p>The name of the Identity Center user attribute to filter on. Valid values are <code>organization</code>, <code>division</code>, <code>department</code>, and <code>costCenter</code>.</p>"""
    values: NotRequired[
        "capo_budgets.types.identity_center_attribute_value_list.IdentityCenterAttributeValueList"
    ]
    """<p>The specific values of the Identity Center user attribute. You can specify 1 to 200 values. Each value is 1 to 1,024 characters long and can't contain control characters.</p>"""
    match_options: NotRequired["capo_budgets.types.match_options.MatchOptions"]
    """<p>The match options that you can use to filter your results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IdentityCenterAttributeValues) -> dict:
    out: dict = {}
    import capo_budgets.types.identity_center_attribute_name

    out["Key"] = (
        capo_budgets.types.identity_center_attribute_name._serialize_aws_json_1_1(
            value["key"]
        )
    )
    if "values" in value:
        import capo_budgets.types.identity_center_attribute_value_list

        out["Values"] = (
            capo_budgets.types.identity_center_attribute_value_list._serialize_aws_json_1_1(
                value["values"]
            )
        )
    if "match_options" in value:
        import capo_budgets.types.match_options

        out["MatchOptions"] = capo_budgets.types.match_options._serialize_aws_json_1_1(
            value["match_options"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> IdentityCenterAttributeValues:
    out: IdentityCenterAttributeValues = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        import capo_budgets.types.identity_center_attribute_name

        out["key"] = (
            capo_budgets.types.identity_center_attribute_name._deserialize_aws_json_1_1(
                data["Key"]
            )
        )
    else:
        import typing

        out["key"] = typing.cast(
            "capo_budgets.types.identity_center_attribute_name.IdentityCenterAttributeName",
            "",
        )
    if data.get("Values") is not None:
        import capo_budgets.types.identity_center_attribute_value_list

        out["values"] = (
            capo_budgets.types.identity_center_attribute_value_list._deserialize_aws_json_1_1(
                data["Values"]
            )
        )
    if data.get("MatchOptions") is not None:
        import capo_budgets.types.match_options

        out["match_options"] = (
            capo_budgets.types.match_options._deserialize_aws_json_1_1(
                data["MatchOptions"]
            )
        )
    return out


def _redact_sensitive(value: IdentityCenterAttributeValues) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "values" in value:
        out["values"] = "*** Sensitive Data Redacted ***"
    return out
