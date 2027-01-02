"""Generated from Smithy shape ``com.amazonaws.acm#InventoryFilterStatement``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.inventory_filter_predicate
    import capo_acm.types.inventory_filter_statement
    import capo_acm.types.inventory_filter_statement_list


class InventoryFilterStatementAndMember(TypedDict, closed=True):
    And: "capo_acm.types.inventory_filter_statement_list.InventoryFilterStatementList"


class InventoryFilterStatementOrMember(TypedDict, closed=True):
    Or: "capo_acm.types.inventory_filter_statement_list.InventoryFilterStatementList"


class InventoryFilterStatementNotMember(TypedDict, closed=True):
    Not: "capo_acm.types.inventory_filter_statement.InventoryFilterStatement"


class InventoryFilterStatementFilterMember(TypedDict, closed=True):
    Filter: "capo_acm.types.inventory_filter_predicate.InventoryFilterPredicate"


InventoryFilterStatement: TypeAlias = (
    InventoryFilterStatementAndMember
    | InventoryFilterStatementOrMember
    | InventoryFilterStatementNotMember
    | InventoryFilterStatementFilterMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryFilterStatement) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InventoryFilterStatement: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "And" in value:
        import capo_acm.types.inventory_filter_statement_list

        return {
            "And": capo_acm.types.inventory_filter_statement_list._serialize_aws_json_1_1(
                value["And"]
            )
        }
    elif "Or" in value:
        import capo_acm.types.inventory_filter_statement_list

        return {
            "Or": capo_acm.types.inventory_filter_statement_list._serialize_aws_json_1_1(
                value["Or"]
            )
        }
    elif "Not" in value:
        import capo_acm.types.inventory_filter_statement

        return {
            "Not": capo_acm.types.inventory_filter_statement._serialize_aws_json_1_1(
                value["Not"]
            )
        }
    elif "Filter" in value:
        import capo_acm.types.inventory_filter_predicate

        return {
            "Filter": capo_acm.types.inventory_filter_predicate._serialize_aws_json_1_1(
                value["Filter"]
            )
        }
    else:
        raise SerializationError("InventoryFilterStatement: no variant present")
