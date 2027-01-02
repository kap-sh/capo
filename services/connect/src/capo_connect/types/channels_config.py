"""Generated from Smithy shape ``com.amazonaws.connect#ChannelsConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.channels_distribution_list


class ChannelsConfig(TypedDict, closed=True):
    distributions: (
        "capo_connect.types.channels_distribution_list.ChannelsDistributionList"
    )
    """<p>The two Amazon Web Services Regions of the traffic distribution group and whether each one is enabled. The list must include each Region exactly once, and at least one Region must be enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelsConfig) -> dict:
    out: dict = {}
    import capo_connect.types.channels_distribution_list

    out["Distributions"] = (
        capo_connect.types.channels_distribution_list._serialize_json(
            value["distributions"]
        )
    )
    return out


def _deserialize_json(data: dict) -> ChannelsConfig:
    out: ChannelsConfig = {}  # type: ignore[typeddict-item]
    if data.get("Distributions") is not None:
        import capo_connect.types.channels_distribution_list

        out["distributions"] = (
            capo_connect.types.channels_distribution_list._deserialize_json(
                data["Distributions"]
            )
        )
    else:
        out["distributions"] = []
    return out
