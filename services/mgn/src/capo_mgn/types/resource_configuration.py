"""Generated from Smithy shape ``com.amazonaws.mgn#ResourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.subnet_configuration


class ResourceConfiguration(TypedDict, closed=True):
    subnet: NotRequired["capo_mgn.types.subnet_configuration.SubnetConfiguration"]
    """<p>Details of the subnet, if the construct is a subnet.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceConfiguration:
    out: ResourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("subnet") is not None:
        import capo_mgn.types.subnet_configuration

        out["subnet"] = capo_mgn.types.subnet_configuration._deserialize_json(
            data["subnet"]
        )
    return out
