"""Generated from Smithy shape ``com.amazonaws.connect#AfterContactWorkConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.after_contact_work_mode
    import capo_connect.types.after_contact_work_time_limit


class AfterContactWorkConfig(TypedDict, closed=True):
    after_contact_work_mode: NotRequired[
        "capo_connect.types.after_contact_work_mode.AfterContactWorkMode"
    ]
    """<p>Specifies how after contact work (ACW) begins when a contact ends.</p> <ul> <li> <p> <code>ON</code> – ACW starts automatically when the contact ends. ACW ends when the agent closes the contact. If <code>AfterContactWorkTimeLimit</code> is greater than 0, ACW also ends when that limit elapses.</p> </li> <li> <p> <code>OFF</code> – ACW does not start. The agent becomes available for the next contact when the contact ends, and <code>AfterContactWorkTimeLimit</code> is not applied.</p> </li> <li> <p> <code>ON_DEMAND</code> – ACW does not start automatically. The agent becomes available for the next contact, but can request ACW for the contact that ended. <code>AfterContactWorkTimeLimit</code> applies to ACW that the agent requests.</p> </li> </ul> <p>If you don't specify a mode, the default is <code>ON</code>.</p>"""
    after_contact_work_time_limit: NotRequired[
        "capo_connect.types.after_contact_work_time_limit.AfterContactWorkTimeLimit"
    ]
    """<p>The after contact work (ACW) timeout duration in seconds. Minimum: 1 second. Maximum: 2,000,000 seconds (24 days). For the CHAT channel, the maximum for a specific duration is 5,400 seconds (90 minutes); higher values end ACW after 90 minutes. For all channels, including chat, you can enter 0 for an indefinite amount of time, meaning agents must manually choose to end ACW.</p> <p>This value applies when <code>AfterContactWorkMode</code> is <code>ON</code>, and to ACW that the agent requests when the mode is <code>ON_DEMAND</code>. It is not applied when the mode is <code>OFF</code>.</p> <p>This parameter is optional. If you omit it in an <code>UpdateUserConfig</code> request, the stored value is unchanged. If you omit it in a <code>CreateUser</code> request, it is set to 0.</p> <note> <p>Newer Amazon Web Services SDK for Go v2, Rust, and Kotlin versions model this parameter as optional. Upgrading to one of these versions can cause compile errors in existing code.</p> <ul> <li> <p>Amazon Web Services SDK for Go v2 – The field type changes from <code>int32</code> to <code>*int32</code>. Set it with <code>aws.Int32(n)</code> and read it with <code>aws.ToInt32</code>.</p> </li> <li> <p>Amazon Web Services SDK for Rust – The accessor returns <code>Option<i32></code> instead of <code>i32</code>. Builder calls are unchanged. Handle the returned value, for example with <code>unwrap_or(0)</code>.</p> </li> <li> <p>Amazon Web Services SDK for Kotlin – The property type changes from <code>Int</code> to <code>Int?</code>. Assignments are unchanged. Handle the returned value, for example with <code>?: 0</code>.</p> </li> </ul> <p>The Amazon Web Services SDKs for Java, Python, JavaScript, and .NET, and the Amazon Web Services CLI, are not affected.</p> </note> <p>We recommend that you set <code>AfterContactWorkTimeLimit</code> explicitly when you want a specific value, including 0 for indefinite ACW time. Treat a missing value in a response as not set.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AfterContactWorkConfig) -> dict:
    out: dict = {}
    if "after_contact_work_mode" in value:
        import capo_connect.types.after_contact_work_mode

        out["AfterContactWorkMode"] = (
            capo_connect.types.after_contact_work_mode._serialize_json(
                value["after_contact_work_mode"]
            )
        )
    if "after_contact_work_time_limit" in value:
        out["AfterContactWorkTimeLimit"] = value["after_contact_work_time_limit"]
    return out


def _deserialize_json(data: dict) -> AfterContactWorkConfig:
    out: AfterContactWorkConfig = {}  # type: ignore[typeddict-item]
    if data.get("AfterContactWorkMode") is not None:
        import capo_connect.types.after_contact_work_mode

        out["after_contact_work_mode"] = (
            capo_connect.types.after_contact_work_mode._deserialize_json(
                data["AfterContactWorkMode"]
            )
        )
    if data.get("AfterContactWorkTimeLimit") is not None:
        out["after_contact_work_time_limit"] = data["AfterContactWorkTimeLimit"]
    return out
