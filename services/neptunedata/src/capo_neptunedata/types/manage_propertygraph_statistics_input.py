"""Generated from Smithy shape ``com.amazonaws.neptunedata#ManagePropertygraphStatisticsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptunedata.types.statistics_auto_generation_mode


class ManagePropertygraphStatisticsInput(TypedDict, closed=True):
    mode: NotRequired[
        "capo_neptunedata.types.statistics_auto_generation_mode.StatisticsAutoGenerationMode"
    ]
    """<p>The statistics generation mode. One of: <code>DISABLE_AUTOCOMPUTE</code>, <code>ENABLE_AUTOCOMPUTE</code>, or <code>REFRESH</code>, the last of which manually triggers DFE statistics generation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ManagePropertygraphStatisticsInput) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_neptunedata.types.statistics_auto_generation_mode

        out["mode"] = (
            capo_neptunedata.types.statistics_auto_generation_mode._serialize_json(
                value["mode"]
            )
        )
    return out
