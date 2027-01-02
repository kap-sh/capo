"""Generated from Smithy shape ``com.amazonaws.signer#SigningJobs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.signing_job

SigningJobs: TypeAlias = list["capo_signer.types.signing_job.SigningJob"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SigningJobs:
    import capo_signer.types.signing_job

    out: SigningJobs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.signing_job._deserialize_json(item))
    return out
