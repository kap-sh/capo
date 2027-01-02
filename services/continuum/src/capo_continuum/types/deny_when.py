"""Generated from Smithy shape ``com.amazonaws.continuum#DenyWhen``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.condition_list


class DenyWhen(TypedDict, closed=True):
    all_of: "capo_continuum.types.condition_list.ConditionList"
    """<p>The conditions, from 1 to 20. All of them must be true for the rule to match.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DenyWhen) -> dict:
    out: dict = {}
    import capo_continuum.types.condition_list

    out["allOf"] = capo_continuum.types.condition_list._serialize_json(value["all_of"])
    return out


def _deserialize_json(data: dict) -> DenyWhen:
    out: DenyWhen = {}  # type: ignore[typeddict-item]
    if data.get("allOf") is not None:
        import capo_continuum.types.condition_list

        out["all_of"] = capo_continuum.types.condition_list._deserialize_json(
            data["allOf"]
        )
    else:
        out["all_of"] = []
    return out
