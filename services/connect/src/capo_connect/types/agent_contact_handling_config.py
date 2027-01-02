"""Generated from Smithy shape ``com.amazonaws.connect#AgentContactHandlingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.after_contact_work_handling


class AgentContactHandlingConfig(TypedDict, closed=True):
    after_contact_work_handling: NotRequired[
        "capo_connect.types.after_contact_work_handling.AfterContactWorkHandling"
    ]
    """<p>Specifies whether after contact work (ACW) is enabled for this contact.</p> <ul> <li> <p> <code>ENABLED</code> – The agent enters ACW when the contact ends.</p> </li> <li> <p> <code>DISABLED</code> – The agent does not enter ACW when the contact ends. The agent becomes available for the next contact.</p> </li> </ul> <p>This value applies only when the ACW mode of the agent is <code>ON_DEMAND</code> for the channel of the contact. If the mode is <code>ON_DEMAND</code> and this value is not set, the agent does not enter ACW.</p> <p>The <code>AfterContactWorkTimeLimit</code> value of the agent applies to ACW that is enabled for this contact.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AgentContactHandlingConfig) -> dict:
    out: dict = {}
    if "after_contact_work_handling" in value:
        import capo_connect.types.after_contact_work_handling

        out["AfterContactWorkHandling"] = (
            capo_connect.types.after_contact_work_handling._serialize_json(
                value["after_contact_work_handling"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AgentContactHandlingConfig:
    out: AgentContactHandlingConfig = {}  # type: ignore[typeddict-item]
    if data.get("AfterContactWorkHandling") is not None:
        import capo_connect.types.after_contact_work_handling

        out["after_contact_work_handling"] = (
            capo_connect.types.after_contact_work_handling._deserialize_json(
                data["AfterContactWorkHandling"]
            )
        )
    return out
