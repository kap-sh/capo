"""Generated from Smithy shape ``com.amazonaws.deadline#RegionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.aws_region


class RegionConfiguration(TypedDict, closed=True):
    region: "capo_deadline.types.aws_region.AwsRegion"
    """The Amazon Web Services Region (for example, <code>us-west-2</code>) in which the fleet can launch workers."""


# --- restJson1 ser/de ---
def _serialize_json(value: RegionConfiguration) -> dict:
    out: dict = {}
    out["region"] = value["region"]
    return out


def _deserialize_json(data: dict) -> RegionConfiguration:
    out: RegionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("region") is not None:
        out["region"] = data["region"]
    else:
        out["region"] = ""
    return out
