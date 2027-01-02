"""Generated from Smithy shape ``com.amazonaws.connect#TelephonyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.distribution_list


class TelephonyConfig(TypedDict, closed=True):
    distributions: "capo_connect.types.distribution_list.DistributionList"
    """<p>Information about traffic distributions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TelephonyConfig) -> dict:
    out: dict = {}
    import capo_connect.types.distribution_list

    out["Distributions"] = capo_connect.types.distribution_list._serialize_json(
        value["distributions"]
    )
    return out


def _deserialize_json(data: dict) -> TelephonyConfig:
    out: TelephonyConfig = {}  # type: ignore[typeddict-item]
    if data.get("Distributions") is not None:
        import capo_connect.types.distribution_list

        out["distributions"] = capo_connect.types.distribution_list._deserialize_json(
            data["Distributions"]
        )
    else:
        out["distributions"] = []
    return out
