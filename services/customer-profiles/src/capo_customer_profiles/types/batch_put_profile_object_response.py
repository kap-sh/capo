"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchPutProfileObjectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.batch_put_profile_object_error_list
    import capo_customer_profiles.types.batch_put_profile_object_response_list


class BatchPutProfileObjectResponse(TypedDict, closed=True):
    successful: NotRequired[
        "capo_customer_profiles.types.batch_put_profile_object_response_list.BatchPutProfileObjectResponseList"
    ]
    """<p>A list of items that were successfully added to the domain.</p>"""
    failed: NotRequired[
        "capo_customer_profiles.types.batch_put_profile_object_error_list.BatchPutProfileObjectErrorList"
    ]
    """<p>A list of items that failed to be added to the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchPutProfileObjectResponse:
    out: BatchPutProfileObjectResponse = {}  # type: ignore[typeddict-item]
    if data.get("Successful") is not None:
        import capo_customer_profiles.types.batch_put_profile_object_response_list

        out["successful"] = (
            capo_customer_profiles.types.batch_put_profile_object_response_list._deserialize_json(
                data["Successful"]
            )
        )
    if data.get("Failed") is not None:
        import capo_customer_profiles.types.batch_put_profile_object_error_list

        out["failed"] = (
            capo_customer_profiles.types.batch_put_profile_object_error_list._deserialize_json(
                data["Failed"]
            )
        )
    return out
