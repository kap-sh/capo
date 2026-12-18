"""Generated from Smithy shape ``com.amazonaws.wellarchitected#DeleteLensInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.client_request_token
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_status_type


class DeleteLensInput(TypedDict, closed=True):
    lens_alias: "capo_wellarchitected.types.lens_alias.LensAlias"
    client_request_token: NotRequired[
        "capo_wellarchitected.types.client_request_token.ClientRequestToken"
    ]
    lens_status: NotRequired[
        "capo_wellarchitected.types.lens_status_type.LensStatusType"
    ]
    """<p>The status of the lens to be deleted.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLensInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLensInput:
    out: DeleteLensInput = {}  # type: ignore[typeddict-item]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    else:
        out["lens_alias"] = ""
    if data.get("ClientRequestToken") is not None:
        out["client_request_token"] = data["ClientRequestToken"]
    if data.get("LensStatus") is not None:
        import capo_wellarchitected.types.lens_status_type

        out["lens_status"] = (
            capo_wellarchitected.types.lens_status_type.deserialize_json(
                data["LensStatus"]
            )
        )
    return out
