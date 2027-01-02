"""Generated from Smithy shape ``com.amazonaws.partnercentralchannel#ProgramManagementAccountHandshakeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_channel.types.program


class ProgramManagementAccountHandshakeDetail(TypedDict, closed=True):
    program: NotRequired["capo_partnercentral_channel.types.program.Program"]
    """<p>The program associated with the handshake.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ProgramManagementAccountHandshakeDetail:
    out: ProgramManagementAccountHandshakeDetail = {}  # type: ignore[typeddict-item]
    if data.get("program") is not None:
        import capo_partnercentral_channel.types.program

        out["program"] = (
            capo_partnercentral_channel.types.program._deserialize_aws_json_1_0(
                data["program"]
            )
        )
    return out
