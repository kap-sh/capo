"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.inventory_expiry_window_options
    import capo_acm.types.inventory_highest_finding_severity_options
    import capo_acm.types.inventory_in_use_options
    import capo_acm.types.inventory_issuance_type_options
    import capo_acm.types.inventory_key_algorithm_options
    import capo_acm.types.inventory_region_options


class InventoryAggregateRequestExpiryWindowMember(TypedDict, closed=True):
    ExpiryWindow: (
        "capo_acm.types.inventory_expiry_window_options.InventoryExpiryWindowOptions"
    )


class InventoryAggregateRequestIssuanceTypeMember(TypedDict, closed=True):
    IssuanceType: (
        "capo_acm.types.inventory_issuance_type_options.InventoryIssuanceTypeOptions"
    )


class InventoryAggregateRequestRegionMember(TypedDict, closed=True):
    Region: "capo_acm.types.inventory_region_options.InventoryRegionOptions"


class InventoryAggregateRequestInUseMember(TypedDict, closed=True):
    InUse: "capo_acm.types.inventory_in_use_options.InventoryInUseOptions"


class InventoryAggregateRequestKeyAlgorithmMember(TypedDict, closed=True):
    KeyAlgorithm: (
        "capo_acm.types.inventory_key_algorithm_options.InventoryKeyAlgorithmOptions"
    )


class InventoryAggregateRequestHighestFindingSeverityMember(TypedDict, closed=True):
    HighestFindingSeverity: "capo_acm.types.inventory_highest_finding_severity_options.InventoryHighestFindingSeverityOptions"


InventoryAggregateRequest: TypeAlias = (
    InventoryAggregateRequestExpiryWindowMember
    | InventoryAggregateRequestIssuanceTypeMember
    | InventoryAggregateRequestRegionMember
    | InventoryAggregateRequestInUseMember
    | InventoryAggregateRequestKeyAlgorithmMember
    | InventoryAggregateRequestHighestFindingSeverityMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryAggregateRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InventoryAggregateRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ExpiryWindow" in value:
        import capo_acm.types.inventory_expiry_window_options

        return {
            "ExpiryWindow": capo_acm.types.inventory_expiry_window_options._serialize_aws_json_1_1(
                value["ExpiryWindow"]
            )
        }
    elif "IssuanceType" in value:
        import capo_acm.types.inventory_issuance_type_options

        return {
            "IssuanceType": capo_acm.types.inventory_issuance_type_options._serialize_aws_json_1_1(
                value["IssuanceType"]
            )
        }
    elif "Region" in value:
        import capo_acm.types.inventory_region_options

        return {
            "Region": capo_acm.types.inventory_region_options._serialize_aws_json_1_1(
                value["Region"]
            )
        }
    elif "InUse" in value:
        import capo_acm.types.inventory_in_use_options

        return {
            "InUse": capo_acm.types.inventory_in_use_options._serialize_aws_json_1_1(
                value["InUse"]
            )
        }
    elif "KeyAlgorithm" in value:
        import capo_acm.types.inventory_key_algorithm_options

        return {
            "KeyAlgorithm": capo_acm.types.inventory_key_algorithm_options._serialize_aws_json_1_1(
                value["KeyAlgorithm"]
            )
        }
    elif "HighestFindingSeverity" in value:
        import capo_acm.types.inventory_highest_finding_severity_options

        return {
            "HighestFindingSeverity": capo_acm.types.inventory_highest_finding_severity_options._serialize_aws_json_1_1(
                value["HighestFindingSeverity"]
            )
        }
    else:
        raise SerializationError("InventoryAggregateRequest: no variant present")
