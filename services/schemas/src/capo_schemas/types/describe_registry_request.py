"""Generated from Smithy shape ``com.amazonaws.schemas#DescribeRegistryRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string


class DescribeRegistryRequest(TypedDict, closed=True):
    registry_name: "capo_schemas.types.__string.__string"
    """<p>The name of the registry.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeRegistryRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeRegistryRequest:
    out: DescribeRegistryRequest = {}  # type: ignore[typeddict-item]
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    else:
        out["registry_name"] = ""
    return out
