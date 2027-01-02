"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#BotVersionReplicaSortBy``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version_replica_sort_attribute
    import capo_lex_models_v2.types.sort_order


class BotVersionReplicaSortBy(TypedDict, closed=True):
    attribute: "capo_lex_models_v2.types.bot_version_replica_sort_attribute.BotVersionReplicaSortAttribute"
    """<p>The attribute of the sort category for the version replicated bots.</p>"""
    order: "capo_lex_models_v2.types.sort_order.SortOrder"
    """<p>The order of the sort category for the version replicated bots.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BotVersionReplicaSortBy) -> dict:
    out: dict = {}
    import capo_lex_models_v2.types.bot_version_replica_sort_attribute

    out["attribute"] = (
        capo_lex_models_v2.types.bot_version_replica_sort_attribute._serialize_json(
            value["attribute"]
        )
    )
    import capo_lex_models_v2.types.sort_order

    out["order"] = capo_lex_models_v2.types.sort_order._serialize_json(value["order"])
    return out
