"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#BrowserActionResult``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.key_press_result
    import capo_bedrock_agentcore.types.key_shortcut_result
    import capo_bedrock_agentcore.types.key_type_result
    import capo_bedrock_agentcore.types.mouse_click_result
    import capo_bedrock_agentcore.types.mouse_drag_result
    import capo_bedrock_agentcore.types.mouse_move_result
    import capo_bedrock_agentcore.types.mouse_scroll_result
    import capo_bedrock_agentcore.types.screenshot_result


class BrowserActionResultMouseClickMember(TypedDict, closed=True):
    mouseClick: "capo_bedrock_agentcore.types.mouse_click_result.MouseClickResult"


class BrowserActionResultMouseMoveMember(TypedDict, closed=True):
    mouseMove: "capo_bedrock_agentcore.types.mouse_move_result.MouseMoveResult"


class BrowserActionResultMouseDragMember(TypedDict, closed=True):
    mouseDrag: "capo_bedrock_agentcore.types.mouse_drag_result.MouseDragResult"


class BrowserActionResultMouseScrollMember(TypedDict, closed=True):
    mouseScroll: "capo_bedrock_agentcore.types.mouse_scroll_result.MouseScrollResult"


class BrowserActionResultKeyTypeMember(TypedDict, closed=True):
    keyType: "capo_bedrock_agentcore.types.key_type_result.KeyTypeResult"


class BrowserActionResultKeyPressMember(TypedDict, closed=True):
    keyPress: "capo_bedrock_agentcore.types.key_press_result.KeyPressResult"


class BrowserActionResultKeyShortcutMember(TypedDict, closed=True):
    keyShortcut: "capo_bedrock_agentcore.types.key_shortcut_result.KeyShortcutResult"


class BrowserActionResultScreenshotMember(TypedDict, closed=True):
    screenshot: "capo_bedrock_agentcore.types.screenshot_result.ScreenshotResult"


BrowserActionResult: TypeAlias = (
    BrowserActionResultMouseClickMember
    | BrowserActionResultMouseMoveMember
    | BrowserActionResultMouseDragMember
    | BrowserActionResultMouseScrollMember
    | BrowserActionResultKeyTypeMember
    | BrowserActionResultKeyPressMember
    | BrowserActionResultKeyShortcutMember
    | BrowserActionResultScreenshotMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrowserActionResult:
    if data.get("mouseClick") is not None:
        import capo_bedrock_agentcore.types.mouse_click_result

        return {
            "mouseClick": capo_bedrock_agentcore.types.mouse_click_result._deserialize_json(
                data["mouseClick"]
            )
        }
    elif data.get("mouseMove") is not None:
        import capo_bedrock_agentcore.types.mouse_move_result

        return {
            "mouseMove": capo_bedrock_agentcore.types.mouse_move_result._deserialize_json(
                data["mouseMove"]
            )
        }
    elif data.get("mouseDrag") is not None:
        import capo_bedrock_agentcore.types.mouse_drag_result

        return {
            "mouseDrag": capo_bedrock_agentcore.types.mouse_drag_result._deserialize_json(
                data["mouseDrag"]
            )
        }
    elif data.get("mouseScroll") is not None:
        import capo_bedrock_agentcore.types.mouse_scroll_result

        return {
            "mouseScroll": capo_bedrock_agentcore.types.mouse_scroll_result._deserialize_json(
                data["mouseScroll"]
            )
        }
    elif data.get("keyType") is not None:
        import capo_bedrock_agentcore.types.key_type_result

        return {
            "keyType": capo_bedrock_agentcore.types.key_type_result._deserialize_json(
                data["keyType"]
            )
        }
    elif data.get("keyPress") is not None:
        import capo_bedrock_agentcore.types.key_press_result

        return {
            "keyPress": capo_bedrock_agentcore.types.key_press_result._deserialize_json(
                data["keyPress"]
            )
        }
    elif data.get("keyShortcut") is not None:
        import capo_bedrock_agentcore.types.key_shortcut_result

        return {
            "keyShortcut": capo_bedrock_agentcore.types.key_shortcut_result._deserialize_json(
                data["keyShortcut"]
            )
        }
    elif data.get("screenshot") is not None:
        import capo_bedrock_agentcore.types.screenshot_result

        return {
            "screenshot": capo_bedrock_agentcore.types.screenshot_result._deserialize_json(
                data["screenshot"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("BrowserActionResult: no recognized variant key")
