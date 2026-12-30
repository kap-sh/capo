"""Generated from Smithy shape ``com.amazonaws.deadline#LicenseEndpointSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.license_endpoint_summary

LicenseEndpointSummaries: TypeAlias = list[
    "capo_deadline.types.license_endpoint_summary.LicenseEndpointSummary"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> LicenseEndpointSummaries:
    import capo_deadline.types.license_endpoint_summary

    out: LicenseEndpointSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_deadline.types.license_endpoint_summary.deserialize_json(item))
    return out
