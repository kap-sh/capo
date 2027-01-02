"""Generated from Smithy shape ``com.amazonaws.customerprofiles#UploadJobsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.upload_job_item

UploadJobsList: TypeAlias = list[
    "capo_customer_profiles.types.upload_job_item.UploadJobItem"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UploadJobsList:
    import capo_customer_profiles.types.upload_job_item

    out: UploadJobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_customer_profiles.types.upload_job_item._deserialize_json(item))
    return out
