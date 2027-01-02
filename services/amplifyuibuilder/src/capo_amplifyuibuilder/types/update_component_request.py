"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#UpdateComponentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.update_component_data
    import capo_amplifyuibuilder.types.uuid


class UpdateComponentRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID for the Amplify app.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is part of the Amplify app.</p>"""
    id: "capo_amplifyuibuilder.types.uuid.Uuid"
    """<p>The unique ID for the component.</p>"""
    client_token: NotRequired["str"]
    """<p>The unique client token.</p>"""
    updated_component: (
        "capo_amplifyuibuilder.types.update_component_data.UpdateComponentData"
    )
    """<p>The configuration of the updated component.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateComponentRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.update_component_data

    out["updatedComponent"] = (
        capo_amplifyuibuilder.types.update_component_data._serialize_json(
            value["updated_component"]
        )
    )
    return out
