"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantCapacityReservationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_preference
    import capo_sagemaker.types.ml_reservation_arn


class ProductionVariantCapacityReservationConfig(TypedDict, closed=True):
    capacity_reservation_preference: NotRequired[
        "capo_sagemaker.types.capacity_reservation_preference.CapacityReservationPreference"
    ]
    """<p>Options that you can choose for the capacity reservation. SageMaker AI supports the following options:</p> <dl> <dt>capacity-reservations-only</dt> <dd> <p>SageMaker AI launches instances only into an ML capacity reservation. If no capacity is available, the instances fail to launch.</p> </dd> </dl>"""
    ml_reservation_arn: NotRequired[
        "capo_sagemaker.types.ml_reservation_arn.MlReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the ML capacity reservation that SageMaker AI applies when it deploys the endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductionVariantCapacityReservationConfig) -> dict:
    out: dict = {}
    if "capacity_reservation_preference" in value:
        import capo_sagemaker.types.capacity_reservation_preference

        out["CapacityReservationPreference"] = (
            capo_sagemaker.types.capacity_reservation_preference._serialize_aws_json_1_1(
                value["capacity_reservation_preference"]
            )
        )
    if "ml_reservation_arn" in value:
        out["MlReservationArn"] = value["ml_reservation_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ProductionVariantCapacityReservationConfig:
    out: ProductionVariantCapacityReservationConfig = {}  # type: ignore[typeddict-item]
    if data.get("CapacityReservationPreference") is not None:
        import capo_sagemaker.types.capacity_reservation_preference

        out["capacity_reservation_preference"] = (
            capo_sagemaker.types.capacity_reservation_preference._deserialize_aws_json_1_1(
                data["CapacityReservationPreference"]
            )
        )
    if data.get("MlReservationArn") is not None:
        out["ml_reservation_arn"] = data["MlReservationArn"]
    return out
