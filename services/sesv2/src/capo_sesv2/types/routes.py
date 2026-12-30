"""Generated from Smithy shape ``com.amazonaws.sesv2#Routes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.route

Routes: TypeAlias = list["capo_sesv2.types.route.Route"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Routes:
    import capo_sesv2.types.route

    out: Routes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.route.deserialize_json(item))
    return out
