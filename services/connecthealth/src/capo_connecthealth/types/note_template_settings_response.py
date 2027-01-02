"""Generated from Smithy shape ``com.amazonaws.connecthealth#NoteTemplateSettingsResponse``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connecthealth.errors import DeserializationError
from capo_connecthealth.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connecthealth.types.custom_template_response
    import capo_connecthealth.types.managed_template_response


class NoteTemplateSettingsResponseManagedTemplateMember(TypedDict, closed=True):
    managedTemplate: (
        "capo_connecthealth.types.managed_template_response.ManagedTemplateResponse"
    )


class NoteTemplateSettingsResponseCustomTemplateMember(TypedDict, closed=True):
    customTemplate: (
        "capo_connecthealth.types.custom_template_response.CustomTemplateResponse"
    )


NoteTemplateSettingsResponse: TypeAlias = (
    NoteTemplateSettingsResponseManagedTemplateMember
    | NoteTemplateSettingsResponseCustomTemplateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NoteTemplateSettingsResponse:
    if data.get("managedTemplate") is not None:
        import capo_connecthealth.types.managed_template_response

        return {
            "managedTemplate": capo_connecthealth.types.managed_template_response._deserialize_json(
                data["managedTemplate"]
            )
        }
    elif data.get("customTemplate") is not None:
        import capo_connecthealth.types.custom_template_response

        return {
            "customTemplate": capo_connecthealth.types.custom_template_response._deserialize_json(
                data["customTemplate"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "NoteTemplateSettingsResponse: no recognized variant key"
        )
