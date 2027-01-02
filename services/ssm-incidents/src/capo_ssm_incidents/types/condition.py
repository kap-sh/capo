"""Generated from Smithy shape ``com.amazonaws.ssmincidents#Condition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ssm_incidents.errors import SerializationError
from capo_ssm_incidents.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import datetime

    import capo_ssm_incidents.types.attribute_value_list


class ConditionBeforeMember(TypedDict, closed=True):
    before: "datetime.datetime"


class ConditionAfterMember(TypedDict, closed=True):
    after: "datetime.datetime"


class ConditionEqualsMember(TypedDict, closed=True):
    equals: "capo_ssm_incidents.types.attribute_value_list.AttributeValueList"


Condition: TypeAlias = (
    ConditionBeforeMember
    | ConditionAfterMember
    | ConditionEqualsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: Condition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Condition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "before" in value:
        import capo_ssm_incidents.types._prelude.timestamp

        return {
            "before": capo_ssm_incidents.types._prelude.timestamp._serialize_json(
                value["before"]
            )
        }
    elif "after" in value:
        import capo_ssm_incidents.types._prelude.timestamp

        return {
            "after": capo_ssm_incidents.types._prelude.timestamp._serialize_json(
                value["after"]
            )
        }
    elif "equals" in value:
        import capo_ssm_incidents.types.attribute_value_list

        return {
            "equals": capo_ssm_incidents.types.attribute_value_list._serialize_json(
                value["equals"]
            )
        }
    else:
        raise SerializationError("Condition: no variant present")
