"""Generated from Smithy shape ``com.amazonaws.ecs#PutAccountSettingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.setting


class PutAccountSettingResponse(TypedDict, closed=True):
    setting: NotRequired["capo_ecs.types.setting.Setting"]
    """<p>The current account setting for a resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutAccountSettingResponse:
    out: PutAccountSettingResponse = {}  # type: ignore[typeddict-item]
    if data.get("setting") is not None:
        import capo_ecs.types.setting

        out["setting"] = capo_ecs.types.setting._deserialize_aws_json_1_1(
            data["setting"]
        )
    return out
