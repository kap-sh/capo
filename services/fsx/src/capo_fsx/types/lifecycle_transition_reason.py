"""Generated from Smithy shape ``com.amazonaws.fsx#LifecycleTransitionReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.error_message
    import capo_fsx.types.ontap_error


class LifecycleTransitionReason(TypedDict, closed=True):
    message: NotRequired["capo_fsx.types.error_message.ErrorMessage"]
    ontap_error: NotRequired["capo_fsx.types.ontap_error.OntapError"]
    """<p>The error returned by ONTAP when an operation on the resource fails. Returned only for certain FSx for ONTAP resources.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LifecycleTransitionReason) -> dict:
    out: dict = {}
    if "message" in value:
        out["Message"] = value["message"]
    if "ontap_error" in value:
        import capo_fsx.types.ontap_error

        out["OntapError"] = capo_fsx.types.ontap_error.serialize_aws_json_1_1(
            value["ontap_error"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> LifecycleTransitionReason:
    out: LifecycleTransitionReason = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("OntapError") is not None:
        import capo_fsx.types.ontap_error

        out["ontap_error"] = capo_fsx.types.ontap_error.deserialize_aws_json_1_1(
            data["OntapError"]
        )
    return out
