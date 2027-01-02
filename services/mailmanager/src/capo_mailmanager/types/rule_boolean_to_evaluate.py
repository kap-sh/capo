"""Generated from Smithy shape ``com.amazonaws.mailmanager#RuleBooleanToEvaluate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_mailmanager.errors import DeserializationError, SerializationError
from capo_mailmanager.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_mailmanager.types.analysis
    import capo_mailmanager.types.rule_boolean_email_attribute
    import capo_mailmanager.types.rule_is_in_address_list


class RuleBooleanToEvaluateAttributeMember(TypedDict, closed=True):
    Attribute: (
        "capo_mailmanager.types.rule_boolean_email_attribute.RuleBooleanEmailAttribute"
    )


class RuleBooleanToEvaluateAnalysisMember(TypedDict, closed=True):
    Analysis: "capo_mailmanager.types.analysis.Analysis"


class RuleBooleanToEvaluateIsInAddressListMember(TypedDict, closed=True):
    IsInAddressList: (
        "capo_mailmanager.types.rule_is_in_address_list.RuleIsInAddressList"
    )


RuleBooleanToEvaluate: TypeAlias = (
    RuleBooleanToEvaluateAttributeMember
    | RuleBooleanToEvaluateAnalysisMember
    | RuleBooleanToEvaluateIsInAddressListMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RuleBooleanToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleBooleanToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.rule_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_boolean_email_attribute._serialize_aws_json_1_0(
                value["Attribute"]
            )
        }
    elif "Analysis" in value:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._serialize_aws_json_1_0(
                value["Analysis"]
            )
        }
    elif "IsInAddressList" in value:
        import capo_mailmanager.types.rule_is_in_address_list

        return {
            "IsInAddressList": capo_mailmanager.types.rule_is_in_address_list._serialize_aws_json_1_0(
                value["IsInAddressList"]
            )
        }
    else:
        raise SerializationError("RuleBooleanToEvaluate: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> RuleBooleanToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.rule_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_boolean_email_attribute._deserialize_aws_json_1_0(
                data["Attribute"]
            )
        }
    elif data.get("Analysis") is not None:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._deserialize_aws_json_1_0(
                data["Analysis"]
            )
        }
    elif data.get("IsInAddressList") is not None:
        import capo_mailmanager.types.rule_is_in_address_list

        return {
            "IsInAddressList": capo_mailmanager.types.rule_is_in_address_list._deserialize_aws_json_1_0(
                data["IsInAddressList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleBooleanToEvaluate: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleBooleanToEvaluate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleBooleanToEvaluate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Attribute" in value:
        import capo_mailmanager.types.rule_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_boolean_email_attribute._serialize_cbor(
                value["Attribute"]
            )
        }
    elif "Analysis" in value:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._serialize_cbor(
                value["Analysis"]
            )
        }
    elif "IsInAddressList" in value:
        import capo_mailmanager.types.rule_is_in_address_list

        return {
            "IsInAddressList": capo_mailmanager.types.rule_is_in_address_list._serialize_cbor(
                value["IsInAddressList"]
            )
        }
    else:
        raise SerializationError("RuleBooleanToEvaluate: no variant present")


def _deserialize_cbor(data: dict) -> RuleBooleanToEvaluate:
    if data.get("Attribute") is not None:
        import capo_mailmanager.types.rule_boolean_email_attribute

        return {
            "Attribute": capo_mailmanager.types.rule_boolean_email_attribute._deserialize_cbor(
                data["Attribute"]
            )
        }
    elif data.get("Analysis") is not None:
        import capo_mailmanager.types.analysis

        return {
            "Analysis": capo_mailmanager.types.analysis._deserialize_cbor(
                data["Analysis"]
            )
        }
    elif data.get("IsInAddressList") is not None:
        import capo_mailmanager.types.rule_is_in_address_list

        return {
            "IsInAddressList": capo_mailmanager.types.rule_is_in_address_list._deserialize_cbor(
                data["IsInAddressList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleBooleanToEvaluate: no recognized variant key")
