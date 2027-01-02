"""Generated from Smithy shape ``com.amazonaws.iotwireless#AbpV1_0_x``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.dev_addr
    import capo_iot_wireless.types.f_cnt_start
    import capo_iot_wireless.types.session_keys_abp_v1_0_x


class AbpV1_0_x(TypedDict, closed=True):
    dev_addr: NotRequired["capo_iot_wireless.types.dev_addr.DevAddr"]
    """<p>The DevAddr value.</p>"""
    session_keys: NotRequired[
        "capo_iot_wireless.types.session_keys_abp_v1_0_x.SessionKeysAbpV1_0_x"
    ]
    """<p>Session keys for ABP v1.0.x</p>"""
    f_cnt_start: NotRequired["capo_iot_wireless.types.f_cnt_start.FCntStart"]
    """<p>The FCnt init value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AbpV1_0_x) -> dict:
    out: dict = {}
    if "dev_addr" in value:
        out["DevAddr"] = value["dev_addr"]
    if "session_keys" in value:
        import capo_iot_wireless.types.session_keys_abp_v1_0_x

        out["SessionKeys"] = (
            capo_iot_wireless.types.session_keys_abp_v1_0_x._serialize_json(
                value["session_keys"]
            )
        )
    if "f_cnt_start" in value:
        out["FCntStart"] = value["f_cnt_start"]
    return out


def _deserialize_json(data: dict) -> AbpV1_0_x:
    out: AbpV1_0_x = {}  # type: ignore[typeddict-item]
    if data.get("DevAddr") is not None:
        out["dev_addr"] = data["DevAddr"]
    if data.get("SessionKeys") is not None:
        import capo_iot_wireless.types.session_keys_abp_v1_0_x

        out["session_keys"] = (
            capo_iot_wireless.types.session_keys_abp_v1_0_x._deserialize_json(
                data["SessionKeys"]
            )
        )
    if data.get("FCntStart") is not None:
        out["f_cnt_start"] = data["FCntStart"]
    return out
