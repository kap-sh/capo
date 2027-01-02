"""Generated from Smithy shape ``com.amazonaws.emrserverless#JobLevelCostAllocationConfiguration``."""

from typing_extensions import NotRequired, TypedDict


class JobLevelCostAllocationConfiguration(TypedDict, closed=True):
    enabled: NotRequired["bool"]
    """<p>Enables job level cost allocation for the application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JobLevelCostAllocationConfiguration) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> JobLevelCostAllocationConfiguration:
    out: JobLevelCostAllocationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out
