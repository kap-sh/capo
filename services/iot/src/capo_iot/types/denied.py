"""Generated from Smithy shape ``com.amazonaws.iot#Denied``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.explicit_deny
    import capo_iot.types.implicit_deny


class Denied(TypedDict, closed=True):
    implicit_deny: NotRequired["capo_iot.types.implicit_deny.ImplicitDeny"]
    """<p>Information that implicitly denies the authorization. When a policy doesn't explicitly deny or allow an action on a resource it is considered an implicit deny.</p>"""
    explicit_deny: NotRequired["capo_iot.types.explicit_deny.ExplicitDeny"]
    """<p>Information that explicitly denies the authorization. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Denied:
    out: Denied = {}  # type: ignore[typeddict-item]
    if data.get("implicitDeny") is not None:
        import capo_iot.types.implicit_deny

        out["implicit_deny"] = capo_iot.types.implicit_deny._deserialize_json(
            data["implicitDeny"]
        )
    if data.get("explicitDeny") is not None:
        import capo_iot.types.explicit_deny

        out["explicit_deny"] = capo_iot.types.explicit_deny._deserialize_json(
            data["explicitDeny"]
        )
    return out
