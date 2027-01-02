"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AnalysisStatusUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_migrationhubstrategy.errors import DeserializationError
from capo_migrationhubstrategy.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.runtime_analysis_status
    import capo_migrationhubstrategy.types.src_code_or_db_analysis_status


class AnalysisStatusUnionRuntimeAnalysisStatusMember(TypedDict, closed=True):
    runtimeAnalysisStatus: (
        "capo_migrationhubstrategy.types.runtime_analysis_status.RuntimeAnalysisStatus"
    )


class AnalysisStatusUnionSrcCodeOrDbAnalysisStatusMember(TypedDict, closed=True):
    srcCodeOrDbAnalysisStatus: "capo_migrationhubstrategy.types.src_code_or_db_analysis_status.SrcCodeOrDbAnalysisStatus"


AnalysisStatusUnion: TypeAlias = (
    AnalysisStatusUnionRuntimeAnalysisStatusMember
    | AnalysisStatusUnionSrcCodeOrDbAnalysisStatusMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalysisStatusUnion:
    if data.get("runtimeAnalysisStatus") is not None:
        return {"runtimeAnalysisStatus": data["runtimeAnalysisStatus"]}
    elif data.get("srcCodeOrDbAnalysisStatus") is not None:
        return {"srcCodeOrDbAnalysisStatus": data["srcCodeOrDbAnalysisStatus"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AnalysisStatusUnion: no recognized variant key")
