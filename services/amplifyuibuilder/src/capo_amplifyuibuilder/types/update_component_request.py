"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#UpdateComponentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_amplifyuibuilder.errors import DeserializationError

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
def serialize_json(value: UpdateComponentRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.update_component_data

    out["updatedComponent"] = (
        capo_amplifyuibuilder.types.update_component_data.serialize_json(
            value["updated_component"]
        )
    )
    return out


def deserialize_json(data: dict) -> UpdateComponentRequest:
    out: UpdateComponentRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("updatedComponent") is not None:
        import capo_amplifyuibuilder.types.update_component_data

        out["updated_component"] = (
            capo_amplifyuibuilder.types.update_component_data.deserialize_json(
                data["updatedComponent"]
            )
        )
    else:
        raise DeserializationError("UpdateComponentRequest.updated_component required")
    return out
