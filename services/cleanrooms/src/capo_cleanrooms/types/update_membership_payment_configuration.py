"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UpdateMembershipPaymentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.membership_job_compute_payment_config
    import capo_cleanrooms.types.membership_ml_payment_config
    import capo_cleanrooms.types.membership_query_compute_payment_config


class UpdateMembershipPaymentConfiguration(TypedDict, closed=True):
    query_compute: NotRequired[
        "capo_cleanrooms.types.membership_query_compute_payment_config.MembershipQueryComputePaymentConfig"
    ]
    machine_learning: NotRequired[
        "capo_cleanrooms.types.membership_ml_payment_config.MembershipMLPaymentConfig"
    ]
    job_compute: NotRequired[
        "capo_cleanrooms.types.membership_job_compute_payment_config.MembershipJobComputePaymentConfig"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateMembershipPaymentConfiguration) -> dict:
    out: dict = {}
    if "query_compute" in value:
        import capo_cleanrooms.types.membership_query_compute_payment_config

        out["queryCompute"] = (
            capo_cleanrooms.types.membership_query_compute_payment_config._serialize_json(
                value["query_compute"]
            )
        )
    if "machine_learning" in value:
        import capo_cleanrooms.types.membership_ml_payment_config

        out["machineLearning"] = (
            capo_cleanrooms.types.membership_ml_payment_config._serialize_json(
                value["machine_learning"]
            )
        )
    if "job_compute" in value:
        import capo_cleanrooms.types.membership_job_compute_payment_config

        out["jobCompute"] = (
            capo_cleanrooms.types.membership_job_compute_payment_config._serialize_json(
                value["job_compute"]
            )
        )
    return out
