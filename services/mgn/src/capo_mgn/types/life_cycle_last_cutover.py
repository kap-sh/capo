"""Generated from Smithy shape ``com.amazonaws.mgn#LifeCycleLastCutover``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.life_cycle_last_cutover_finalized
    import capo_mgn.types.life_cycle_last_cutover_initiated
    import capo_mgn.types.life_cycle_last_cutover_reverted


class LifeCycleLastCutover(TypedDict, closed=True):
    initiated: NotRequired[
        "capo_mgn.types.life_cycle_last_cutover_initiated.LifeCycleLastCutoverInitiated"
    ]
    """<p>Lifecycle last Cutover initiated.</p>"""
    reverted: NotRequired[
        "capo_mgn.types.life_cycle_last_cutover_reverted.LifeCycleLastCutoverReverted"
    ]
    """<p>Lifecycle last Cutover reverted.</p>"""
    finalized: NotRequired[
        "capo_mgn.types.life_cycle_last_cutover_finalized.LifeCycleLastCutoverFinalized"
    ]
    """<p>Lifecycle Cutover finalized date and time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastCutover:
    out: LifeCycleLastCutover = {}  # type: ignore[typeddict-item]
    if data.get("initiated") is not None:
        import capo_mgn.types.life_cycle_last_cutover_initiated

        out["initiated"] = (
            capo_mgn.types.life_cycle_last_cutover_initiated._deserialize_json(
                data["initiated"]
            )
        )
    if data.get("reverted") is not None:
        import capo_mgn.types.life_cycle_last_cutover_reverted

        out["reverted"] = (
            capo_mgn.types.life_cycle_last_cutover_reverted._deserialize_json(
                data["reverted"]
            )
        )
    if data.get("finalized") is not None:
        import capo_mgn.types.life_cycle_last_cutover_finalized

        out["finalized"] = (
            capo_mgn.types.life_cycle_last_cutover_finalized._deserialize_json(
                data["finalized"]
            )
        )
    return out
