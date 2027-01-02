"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#PresenterOnlyConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.presenter_position


class PresenterOnlyConfiguration(TypedDict, closed=True):
    presenter_position: NotRequired[
        "capo_chime_sdk_media_pipelines.types.presenter_position.PresenterPosition"
    ]
    """<p>Defines the position of the presenter video tile. Default: <code>TopRight</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PresenterOnlyConfiguration) -> dict:
    out: dict = {}
    if "presenter_position" in value:
        import capo_chime_sdk_media_pipelines.types.presenter_position

        out["PresenterPosition"] = (
            capo_chime_sdk_media_pipelines.types.presenter_position._serialize_json(
                value["presenter_position"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PresenterOnlyConfiguration:
    out: PresenterOnlyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("PresenterPosition") is not None:
        import capo_chime_sdk_media_pipelines.types.presenter_position

        out["presenter_position"] = (
            capo_chime_sdk_media_pipelines.types.presenter_position._deserialize_json(
                data["PresenterPosition"]
            )
        )
    return out
