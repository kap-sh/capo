"""Generated from Smithy shape ``com.amazonaws.workspacesweb#CookieSpecifications``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces_web.types.cookie_specification

CookieSpecifications: TypeAlias = list[
    "capo_workspaces_web.types.cookie_specification.CookieSpecification"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CookieSpecifications) -> list:
    import capo_workspaces_web.types.cookie_specification

    out: list = []
    for item in value:
        out.append(capo_workspaces_web.types.cookie_specification._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CookieSpecifications:
    import capo_workspaces_web.types.cookie_specification

    out: CookieSpecifications = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces_web.types.cookie_specification._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: CookieSpecifications) -> list[Any]:
    import capo_workspaces_web.types.cookie_specification

    return [
        capo_workspaces_web.types.cookie_specification._redact_sensitive(item)
        for item in value
    ]
