"""Generated from Smithy shape ``com.amazonaws.iot#ExplicitDeny``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.policies


class ExplicitDeny(TypedDict, closed=True):
    policies: NotRequired["capo_iot.types.policies.Policies"]
    """<p>The policies that denied the authorization.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExplicitDeny:
    out: ExplicitDeny = {}  # type: ignore[typeddict-item]
    if data.get("policies") is not None:
        import capo_iot.types.policies

        out["policies"] = capo_iot.types.policies._deserialize_json(data["policies"])
    return out
