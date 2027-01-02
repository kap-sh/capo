"""Generated from Smithy shape ``com.amazonaws.iot#ImplicitDeny``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policies


class ImplicitDeny(TypedDict, closed=True):
    policies: NotRequired["capo_iot.types.policies.Policies"]
    """<p>Policies that don't contain a matching allow or deny statement for the specified action on the specified resource. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImplicitDeny:
    out: ImplicitDeny = {}  # type: ignore[typeddict-item]
    if data.get("policies") is not None:
        import capo_iot.types.policies

        out["policies"] = capo_iot.types.policies._deserialize_json(data["policies"])
    return out
