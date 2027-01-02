"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#FulfillmentDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_benefits.errors import DeserializationError
from capo_partnercentral_benefits.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.access_details
    import capo_partnercentral_benefits.types.consumable_details
    import capo_partnercentral_benefits.types.credit_details
    import capo_partnercentral_benefits.types.disbursement_details


class FulfillmentDetailsDisbursementDetailsMember(TypedDict, closed=True):
    DisbursementDetails: (
        "capo_partnercentral_benefits.types.disbursement_details.DisbursementDetails"
    )


class FulfillmentDetailsConsumableDetailsMember(TypedDict, closed=True):
    ConsumableDetails: (
        "capo_partnercentral_benefits.types.consumable_details.ConsumableDetails"
    )


class FulfillmentDetailsCreditDetailsMember(TypedDict, closed=True):
    CreditDetails: "capo_partnercentral_benefits.types.credit_details.CreditDetails"


class FulfillmentDetailsAccessDetailsMember(TypedDict, closed=True):
    AccessDetails: "capo_partnercentral_benefits.types.access_details.AccessDetails"


FulfillmentDetails: TypeAlias = (
    FulfillmentDetailsDisbursementDetailsMember
    | FulfillmentDetailsConsumableDetailsMember
    | FulfillmentDetailsCreditDetailsMember
    | FulfillmentDetailsAccessDetailsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> FulfillmentDetails:
    if data.get("DisbursementDetails") is not None:
        import capo_partnercentral_benefits.types.disbursement_details

        return {
            "DisbursementDetails": capo_partnercentral_benefits.types.disbursement_details._deserialize_aws_json_1_0(
                data["DisbursementDetails"]
            )
        }
    elif data.get("ConsumableDetails") is not None:
        import capo_partnercentral_benefits.types.consumable_details

        return {
            "ConsumableDetails": capo_partnercentral_benefits.types.consumable_details._deserialize_aws_json_1_0(
                data["ConsumableDetails"]
            )
        }
    elif data.get("CreditDetails") is not None:
        import capo_partnercentral_benefits.types.credit_details

        return {
            "CreditDetails": capo_partnercentral_benefits.types.credit_details._deserialize_aws_json_1_0(
                data["CreditDetails"]
            )
        }
    elif data.get("AccessDetails") is not None:
        import capo_partnercentral_benefits.types.access_details

        return {
            "AccessDetails": capo_partnercentral_benefits.types.access_details._deserialize_aws_json_1_0(
                data["AccessDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FulfillmentDetails: no recognized variant key")
