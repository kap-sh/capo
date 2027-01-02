"""Generated from Smithy shape ``com.amazonaws.customerprofiles#IdentityResolutionJobsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.identity_resolution_job

IdentityResolutionJobsList: TypeAlias = list[
    "capo_customer_profiles.types.identity_resolution_job.IdentityResolutionJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IdentityResolutionJobsList:
    import capo_customer_profiles.types.identity_resolution_job

    out: IdentityResolutionJobsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.identity_resolution_job._deserialize_json(item)
        )
    return out
