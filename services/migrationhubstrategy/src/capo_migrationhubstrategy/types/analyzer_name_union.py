"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#AnalyzerNameUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_migrationhubstrategy.errors import DeserializationError
from capo_migrationhubstrategy.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.binary_analyzer_name
    import capo_migrationhubstrategy.types.run_time_analyzer_name
    import capo_migrationhubstrategy.types.source_code_analyzer_name


class AnalyzerNameUnionBinaryAnalyzerNameMember(TypedDict, closed=True):
    binaryAnalyzerName: (
        "capo_migrationhubstrategy.types.binary_analyzer_name.BinaryAnalyzerName"
    )


class AnalyzerNameUnionRunTimeAnalyzerNameMember(TypedDict, closed=True):
    runTimeAnalyzerName: (
        "capo_migrationhubstrategy.types.run_time_analyzer_name.RunTimeAnalyzerName"
    )


class AnalyzerNameUnionSourceCodeAnalyzerNameMember(TypedDict, closed=True):
    sourceCodeAnalyzerName: "capo_migrationhubstrategy.types.source_code_analyzer_name.SourceCodeAnalyzerName"


AnalyzerNameUnion: TypeAlias = (
    AnalyzerNameUnionBinaryAnalyzerNameMember
    | AnalyzerNameUnionRunTimeAnalyzerNameMember
    | AnalyzerNameUnionSourceCodeAnalyzerNameMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AnalyzerNameUnion:
    if data.get("binaryAnalyzerName") is not None:
        return {"binaryAnalyzerName": data["binaryAnalyzerName"]}
    elif data.get("runTimeAnalyzerName") is not None:
        return {"runTimeAnalyzerName": data["runTimeAnalyzerName"]}
    elif data.get("sourceCodeAnalyzerName") is not None:
        return {"sourceCodeAnalyzerName": data["sourceCodeAnalyzerName"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AnalyzerNameUnion: no recognized variant key")
