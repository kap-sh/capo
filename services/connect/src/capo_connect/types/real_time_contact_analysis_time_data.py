"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisTimeData``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError
from capo_connect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_time_instant


class RealTimeContactAnalysisTimeDataAbsoluteTimeMember(TypedDict, closed=True):
    AbsoluteTime: "capo_connect.types.real_time_contact_analysis_time_instant.RealTimeContactAnalysisTimeInstant"


RealTimeContactAnalysisTimeData: TypeAlias = (
    RealTimeContactAnalysisTimeDataAbsoluteTimeMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RealTimeContactAnalysisTimeData:
    if data.get("AbsoluteTime") is not None:
        import capo_connect.types.real_time_contact_analysis_time_instant

        return {
            "AbsoluteTime": capo_connect.types.real_time_contact_analysis_time_instant._deserialize_json(
                data["AbsoluteTime"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "RealTimeContactAnalysisTimeData: no recognized variant key"
        )
