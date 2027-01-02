"""Generated from Smithy shape ``com.amazonaws.mgn#LifeCycleLastTest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.life_cycle_last_test_finalized
    import capo_mgn.types.life_cycle_last_test_initiated
    import capo_mgn.types.life_cycle_last_test_reverted


class LifeCycleLastTest(TypedDict, closed=True):
    initiated: NotRequired[
        "capo_mgn.types.life_cycle_last_test_initiated.LifeCycleLastTestInitiated"
    ]
    """<p>Lifecycle last Test initiated.</p>"""
    reverted: NotRequired[
        "capo_mgn.types.life_cycle_last_test_reverted.LifeCycleLastTestReverted"
    ]
    """<p>Lifecycle last Test reverted.</p>"""
    finalized: NotRequired[
        "capo_mgn.types.life_cycle_last_test_finalized.LifeCycleLastTestFinalized"
    ]
    """<p>Lifecycle last Test finalized.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LifeCycleLastTest:
    out: LifeCycleLastTest = {}  # type: ignore[typeddict-item]
    if data.get("initiated") is not None:
        import capo_mgn.types.life_cycle_last_test_initiated

        out["initiated"] = (
            capo_mgn.types.life_cycle_last_test_initiated._deserialize_json(
                data["initiated"]
            )
        )
    if data.get("reverted") is not None:
        import capo_mgn.types.life_cycle_last_test_reverted

        out["reverted"] = (
            capo_mgn.types.life_cycle_last_test_reverted._deserialize_json(
                data["reverted"]
            )
        )
    if data.get("finalized") is not None:
        import capo_mgn.types.life_cycle_last_test_finalized

        out["finalized"] = (
            capo_mgn.types.life_cycle_last_test_finalized._deserialize_json(
                data["finalized"]
            )
        )
    return out
